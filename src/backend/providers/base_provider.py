from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Optional

# Standard response format for ANY LLM
@dataclass
class ProviderResponse:
    content: str
    model: str
    tokens_used: int
    cost: float
    latency_ms: float

# Standard error classification for fallback logic
@dataclass
class ProviderError:
    error_type: str  # "rate_limit", "api_error", "timeout", "invalid_request"
    message: str
    retry_after: Optional[int] = None

# Contract that every provider must obey
class LLMProvider(ABC):

    def __init__(self, api_key: str, model: str):
        self.api_key = api_key
        self.model = model

    @abstractmethod
    def generate(self, prompt: str, max_tokens: int = 500) -> ProviderResponse:
        """Generate text from this provider"""
        pass

    @abstractmethod
    def classify_error(self, error: Exception) -> ProviderError:
        """Normalize errors for router"""
        pass
