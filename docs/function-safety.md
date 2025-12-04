# AI Resume Analyzer — Function Calling Safety Documentation (Week 8)

## 🧠 Overview

The **AI Resume Analyzer** uses a **Direct Function Calling** architecture (Path B).  
This means the system executes a fixed pipeline:

1. `extract_job_requirements`
2. `analyze_resume`
3. `score_resume_against_job`
4. `format_resume_report`

There is **no agent**, no multi-step reasoning loop, and no dynamic tool selection.  
This makes safety enforcement **simpler, stricter, and more reliable**.

All safety controls are implemented inside:

```
src/backend/safety/production_function_caller.py
```

---

# 🔐 1. Function Authorization

Each function has a permission level.  
Because our app only *reads and processes text*, all functions require **read** access.

| Function Name               | Permission | Reason |
|-----------------------------|------------|--------|
| extract_job_requirements    | read       | Reads job description only |
| analyze_resume              | read       | Reads resume content only |
| score_resume_against_job    | read       | Pure computation, no side effects |
| format_resume_report        | read       | Formats final result |

No function performs writes, database mutations, file editing, or remote actions.

---

# 🛡️ 2. Safety Features (Implemented in Code)

The `production_function_caller.py` file implements **all 9 required safety features**:

### ✔ Timeout Protection
Each function call has a maximum execution time  
(default: **5 seconds**).  
If the timeout is exceeded → retry or fail gracefully.

### ✔ Retry Logic (Exponential Backoff)
For transient errors:
```
Wait: 1s → 2s → 4s (+ jitter)
```
Retries stop after 3 attempts.

### ✔ Circuit Breaker
A function enters OPEN state after **5 consecutive failures**:

- While OPEN: function is **blocked**  
- After 60 seconds: enters HALF_OPEN  
- On next success: returns to CLOSED  

Prevents repeated calling of a broken subsystem.

### ✔ Authorization Checks
User roles are validated before each function call.

Unauthorized calls → immediate `PermissionError`.

### ✔ Input Validation (Pydantic)
All arguments are validated using Pydantic models such as:

- `ExtractJobInput`
- `AnalyzeResumeInput`
- `ScoreInput`
- `FormatReportInput`

Invalid or harmful inputs are blocked before execution.

### ✔ Cost Tracking
Per-request budget: **$0.50 maximum**.  
The system tracks cost per function and stops execution if the limit is exceeded.

### ✔ Audit Logging (JSON)
Every function call logs:

- timestamp  
- user_id  
- function name  
- arguments summary  
- result summary  
- success/failure  
- cost  
- latency  

File stored here:

```
logs/function_audit.log
```

### ✔ Graceful Degradation
If an error occurs:
- System NEVER crashes  
- Return a structured error message  
- Continue running other requests  

### ✔ No Infinite Loops
The pipeline is **fixed** and cannot recursively call itself.  
There is no agent reasoning loop.

---

# ⚠️ 3. Failure Scenarios & How the System Handles Them

### **Scenario 1 — LLM Timeout**
**Cause:** Long response time  
**Handling:**  
- Timeouts enforced  
- Retries with exponential backoff  
- Circuit breaker after repeated failures  
- Returns safe fallback message  

---

### **Scenario 2 — Circuit Breaker Activation**
**Cause:** Persistent failures from a function  
**Handling:**  
- Breaker OPEN → skips calling that function  
- Protects system from cascading failures  
- Retry allowed only when HALF_OPEN  

---

### **Scenario 3 — Unauthorized Function Call**
**Cause:** User with insufficient permissions  
**Handling:**  
- Immediate rejection  
- Logged in audit system  
- No execution occurs  

---

### **Scenario 4 — Cost Limit Exceeded**
**Cause:** Too many expensive operations  
**Handling:**  
- Immediately abort remaining steps  
- Return partial result  
- Log limit-exceeded event  

---

### **Scenario 5 — Input Validation Errors**
**Cause:** Bad job description or resume input  
**Handling:**  
- Rejected by Pydantic  
- No function is executed  
- Logged as error  
- User receives readable message  

---

# 🧾 4. Audit Log Format

Stored in:

```
logs/function_audit.log
```

Each entry is JSON:

```json
{
  "timestamp": 1733350021.42,
  "user_id": "demo_user",
  "function_name": "score_resume_against_job",
  "args": { "job_profile": "...", "resume_profile": "..." },
  "result_summary": "score=78",
  "latency_ms": 184,
  "cost_usd": 0.0032,
  "success": true
}
```

### 🔒 Privacy Protection
We do **NOT** log:
- Resume content  
- Job descriptions  
- PII  
- Emails  
- Phone numbers  

Only *summaries* are logged.

---

# 💰 5. Cost Controls

Rules:
- **$0.50 per request max**
- Hard stop when limit reached
- Cost of each function recorded
- Total cost returned in final response

Ensures predictable billing.

---

# 🔒 6. Security Notes

- No external writes  
- No agent loops  
- No arbitrary tool execution  
- All input validated  
- Error messages sanitized  
- Logging is safe and PII-free  

---

# 🧪 7. Testing Strategy

Safety is validated via tests in:

```
src/tests/test_function_safety.py
```

Tests include:

- timeout simulation  
- retry flow  
- circuit breaker transitions  
- cost limit enforcement  
- unauthorized access  
- validation failure  
- audit log generation  

All must pass for Week 8.

---

# 🏁 Conclusion

The **AI Resume Analyzer** now has a **fully production-ready safety system** using Direct Function Calling.  
All required Week 8 safety components are implemented, tested, and documented.
