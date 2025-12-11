"""
production_function_caller.py

Safety-first function calling layer for the AI Resume Analyzer.
"""

from __future__ import annotations

import json
import logging
import os
import random
import time
from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Any, Callable, Dict, List, Optional, Type

from pydantic import BaseModel, ValidationError

# NEW: caching utilities
from src.backend.utils.cache import cached, make_cache_key, CACHE


# ---------------------------------------------------------------------------
# Helper dataclass: configuration for each function
# ---------------------------------------------------------------------------

@dataclass
class FunctionConfig:
    name: str
    func: Callable[..., Any]
    input_model: Optional[Type[BaseModel]] = None
    permission: str = "read"
    timeout_seconds: int = 5
    base_cost_usd: float = 0.001


PERMISSION_LEVEL = {"read": 1, "write": 2, "admin": 3}


class ProductionFunctionCaller:
    """
    Production-ready function calling system without ReAct loop.

    Safety features:
    - Timeouts
    - Retry with exponential backoff
    - Circuit breakers
    - Authorization
    - Cost tracking
    - JSON audit logs
    """

    def __init__(
        self,
        functions: List[FunctionConfig],
        timeout_per_function: int = 5,
        cost_limit_usd: float = 0.50,
        user_id: Optional[str] = None,
    ) -> None:
        self.functions: Dict[str, FunctionConfig] = {f.name: f for f in functions}
        self.timeout_per_function = timeout_per_function
        self.cost_limit_usd = cost_limit_usd
        self.user_id = user_id

        self.total_cost: float = 0.0

        self.circuit_breakers: Dict[str, Dict[str, Any]] = {}
        self.circuit_failure_threshold = 5
        self.circuit_open_seconds = 60

        self.audit_logger = self._setup_audit_logger()

    # -----------------------------------------------------------------------
    # Public entrypoint
    # -----------------------------------------------------------------------

    def execute(
        self,
        user_query: str,
        function_name: str,
        raw_args: Dict[str, Any],
    ) -> Dict[str, Any]:
        start_time = time.time()
        errors: List[str] = []
        functions_called: List[str] = []

        try:
            self._check_cost_limit()

            result = self._execute_function_safely(function_name, raw_args)
            functions_called.append(function_name)

            execution_time = int((time.time() - start_time) * 1000)

            success_flag = not (isinstance(result, dict) and "error" in result)
            if not success_flag:
                errors.append(str(result.get("error")))

            return {
                "success": success_flag,
                "result": result,
                "cost_usd": round(self.total_cost, 4),
                "functions_called": functions_called,
                "errors": errors,
                "execution_time_ms": execution_time,
            }

        except Exception as e:
            execution_time = int((time.time() - start_time) * 1000)

            self.audit_logger.error(
                f"Execution failed: {e}",
                extra={
                    "event": "execution_failed",
                    "user_id": self.user_id,
                    "function_name": function_name,
                    "error": str(e),
                },
            )

            return {
                "success": False,
                "result": "I encountered an error processing your request.",
                "cost_usd": round(self.total_cost, 4),
                "functions_called": functions_called,
                "errors": [str(e)],
                "execution_time_ms": execution_time,
            }

    # -----------------------------------------------------------------------
    # Core safety wrapper – now with caching added
    # -----------------------------------------------------------------------

    def _execute_function_safely(
        self,
        function_name: str,
        args: Dict[str, Any],
    ) -> Dict[str, Any]:

        start_time = time.time()

        if function_name not in self.functions:
            raise ValueError(f"Unknown function: {function_name}")

        config = self.functions[function_name]

        try:
            # 1. Authorization
            self._authorize_function(function_name)

            # 2. Validate inputs
            validated_args = self._validate_function_args(function_name, args)

            # 3. Circuit breaker
            if not self._check_circuit_breaker(function_name):
                raise RuntimeError(f"Circuit breaker OPEN for {function_name}")

            # ---------------- FUNCTION-LEVEL CACHING --------------------
            cache_key = make_cache_key(function_name, **validated_args)

            if cache_key in CACHE:
                print(f"🔵 FUNCTION CACHE HIT — {function_name}")
                return CACHE[cache_key]

            print(f"🟡 FUNCTION CACHE MISS — {function_name}")
            # ------------------------------------------------------------

            # 4. Execute with timeout + retry
            result = self._execute_with_timeout_and_retry(function_name, validated_args)

            # 5. Cost tracking
            cost = self._calculate_function_cost(function_name, validated_args, result)
            self.total_cost += cost

            latency_ms = int((time.time() - start_time) * 1000)

            # 6. Audit logging
            self._log_function_execution(
                function_name=function_name,
                args=validated_args,
                result=result,
                cost=cost,
                latency_ms=latency_ms,
                success=True,
            )

            # 7. Circuit breaker success update
            self._record_circuit_breaker_success(function_name)

            # 8. Store successful result in cache
            if not (isinstance(result, dict) and "error" in result):
                CACHE[cache_key] = result

            return result

        except Exception as e:
            latency_ms = int((time.time() - start_time) * 1000)

            # log failure
            self._log_function_execution(
                function_name=function_name,
                args=args,
                result={"error": str(e)},
                cost=0.0,
                latency_ms=latency_ms,
                success=False,
            )

            # circuit breaker failure update
            self._record_circuit_breaker_failure(function_name)

            return {"error": str(e)}

    # -----------------------------------------------------------------------
    # Execution + retry + timeout
    # -----------------------------------------------------------------------

    def _execute_with_timeout_and_retry(
        self,
        function_name: str,
        args: Dict[str, Any],
        max_retries: int = 3,
    ) -> Any:

        attempt = 0
        backoff = 1.0

        while True:
            attempt += 1
            try:
                return self._execute_function(function_name, args)
            except (TimeoutError, ConnectionError) as e:
                if attempt > max_retries:
                    raise RuntimeError(
                        f"Function {function_name} failed after {max_retries} retries: {e}"
                    )
                sleep_for = backoff + random.uniform(0, 0.5)
                time.sleep(sleep_for)
                backoff *= 2
            except Exception:
                raise

    def _execute_function(
        self,
        function_name: str,
        args: Dict[str, Any],
    ) -> Any:

        config = self.functions[function_name]
        timeout = config.timeout_seconds or self.timeout_per_function

        start_time = time.time()
        result = config.func(**args)
        elapsed = time.time() - start_time

        if elapsed > timeout:
            raise TimeoutError(
                f"Function {function_name} exceeded timeout "
                f"{timeout}s (took {elapsed:.2f}s)"
            )

        return result

    # -----------------------------------------------------------------------
    # Authorization
    # -----------------------------------------------------------------------

    def _get_user_role(self) -> str:
        if not self.user_id:
            return "read"
        if str(self.user_id).endswith(":admin"):
            return "admin"
        return "read"

    def _authorize_function(self, function_name: str) -> None:
        config = self.functions[function_name]
        required_level = PERMISSION_LEVEL.get(config.permission, 1)
        user_level = PERMISSION_LEVEL.get(self._get_user_role(), 1)

        if user_level < required_level:
            raise PermissionError(
                f"User {self.user_id} not authorized to call {function_name} "
                f"(required={config.permission})"
            )

    # -----------------------------------------------------------------------
    # Input validation
    # -----------------------------------------------------------------------

    def _validate_function_args(
        self,
        function_name: str,
        args: Dict[str, Any],
    ) -> Dict[str, Any]:

        config = self.functions[function_name]
        model_cls = config.input_model

        if model_cls is None:
            return args

        try:
            model = model_cls(**args)
        except ValidationError as ve:
            raise ValueError(f"Invalid arguments for {function_name}: {ve}")

        return model.dict()

    # -----------------------------------------------------------------------
    # Circuit breaker
    # -----------------------------------------------------------------------

    def _get_circuit_state(self, function_name: str) -> Dict[str, Any]:
        if function_name not in self.circuit_breakers:
            self.circuit_breakers[function_name] = {
                "state": "CLOSED",
                "failure_count": 0,
                "opened_at": None,
            }
        return self.circuit_breakers[function_name]

    def _check_circuit_breaker(self, function_name: str) -> bool:

        state = self._get_circuit_state(function_name)

        if state["state"] == "CLOSED":
            return True

        if state["state"] == "OPEN":
            opened_at = state["opened_at"]
            if opened_at and datetime.utcnow() - opened_at > timedelta(
                seconds=self.circuit_open_seconds
            ):
                state["state"] = "HALF_OPEN"
                state["failure_count"] = 0
                return True
            return False

        if state["state"] == "HALF_OPEN":
            return True

        return True

    def _record_circuit_breaker_success(self, function_name: str) -> None:
        state = self._get_circuit_state(function_name)
        if state["state"] in ("OPEN", "HALF_OPEN"):
            state["state"] = "CLOSED"
        state["failure_count"] = 0
        state["opened_at"] = None

    def _record_circuit_breaker_failure(self, function_name: str) -> None:
        state = self._get_circuit_state(function_name)
        state["failure_count"] += 1

        if state["state"] == "HALF_OPEN":
            state["state"] = "OPEN"
            state["opened_at"] = datetime.utcnow()
            return

        if state["state"] == "CLOSED" and state["failure_count"] >= self.circuit_failure_threshold:
            state["state"] = "OPEN"
            state["opened_at"] = datetime.utcnow()

    # -----------------------------------------------------------------------
    # Cost tracking
    # -----------------------------------------------------------------------

    def _calculate_function_cost(
        self,
        function_name: str,
        args: Dict[str, Any],
        result: Any,
    ) -> float:

        config = self.functions[function_name]
        return config.base_cost_usd

    def _check_cost_limit(self) -> None:
        if self.total_cost >= self.cost_limit_usd:
            raise RuntimeError(
                f"Cost limit ${self.cost_limit_usd:.2f} exceeded "
                f"(current: ${self.total_cost:.4f})"
            )

    # -----------------------------------------------------------------------
    # Audit logging
    # -----------------------------------------------------------------------

    def _setup_audit_logger(self, log_file_path: Optional[str] = None) -> logging.Logger:

        if log_file_path is None:
            os.makedirs("logs", exist_ok=True)
            log_file_path = os.path.join("logs", "function_audit.log")

        logger = logging.getLogger("function_audit")
        logger.setLevel(logging.INFO)

        if not any(
            isinstance(h, logging.FileHandler) and h.baseFilename == log_file_path
            for h in logger.handlers
        ):
            fh = logging.FileHandler(log_file_path)
            fh.setLevel(logging.INFO)

            class JsonFormatter(logging.Formatter):
                def format(self, record: logging.LogRecord) -> str:
                    payload = {
                        "timestamp": datetime.utcnow().isoformat() + "Z",
                        "level": record.levelname,
                        "message": record.getMessage(),
                        "user_id": getattr(record, "user_id", None),
                        "event": getattr(record, "event", None),
                        "extra": {
                            k: v
                            for k, v in record.__dict__.items()
                            if k not in {
                                "msg", "args", "levelname", "levelno", "pathname",
                                "filename", "module", "exc_info", "exc_text",
                                "stack_info", "lineno", "funcName", "created",
                                "msecs", "relativeCreated", "thread", "threadName",
                                "processName", "process", "name",
                            }
                        },
                    }
                    return json.dumps(payload, ensure_ascii=False)

            fh.setFormatter(JsonFormatter())
            logger.addHandler(fh)

        return logger

    def _log_function_execution(
        self,
        function_name: str,
        args: Any,
        result: Any,
        cost: float,
        latency_ms: int,
        success: bool,
    ) -> None:

        safe_args = self._redact_args(args)
        safe_result = self._redact_result(result)

        self.audit_logger.info(
            f"Function {function_name} executed",
            extra={
                "event": "function_execution",
                "user_id": self.user_id,
                "function_name": function_name,
                "success": success,
                "cost_usd": round(cost, 6),
                "latency_ms": latency_ms,
                "args": safe_args,
                "result_summary": str(safe_result)[:300],
            },
        )

    @staticmethod
    def _redact_args(args: Any) -> Any:
        if not isinstance(args, dict):
            return args

        redacted = dict(args)
        for key in list(redacted.keys()):
            lowered = str(key).lower()
            if any(s in lowered for s in ["password", "secret", "token"]):
                redacted[key] = "***REDACTED***"
        return redacted

    @staticmethod
    def _redact_result(result: Any) -> Any:
        return result

    # -----------------------------------------------------------------------
    # Optional LLM helpers (not used in this workflow)
    # -----------------------------------------------------------------------

    def _call_llm_with_safety(self, user_query: str) -> Any:
        raise NotImplementedError("LLM-based selection not used.")

    def _format_result_with_llm(self, user_query: str, result: Any) -> str:
        return json.dumps(result, ensure_ascii=False, indent=2)
