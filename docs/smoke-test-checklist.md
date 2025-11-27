# Smoke Test Checklist

**Project:** AI Resume Analyzer  
**Team:** RoboSapiens  
**Test Date:** 11/27/2025  
**Tested By:** Anna Phartladze, Mamuka Lomjaria, Mikheil Dumbadze, Nini Mikadze, Elene Margalitadze 

This checklist validates that critical system functionality works before proceeding to Week 8 agent orchestration. For each test, mark **PASS** or **FAIL** and provide evidence.

---

## Instructions

1. Run each test in order  
2. Mark result: **✅ PASS** or **❌ FAIL**  
3. Collect evidence (log snippet, screenshot, measurement)  
4. For failures: document why and mitigation plan  
5. Store all evidence in `docs/evidence/` folder

---

# --------------------------------------------
# CORE FUNCTIONALITY TESTS
# --------------------------------------------

---

## Test 1: End-to-End Request Flow

**Purpose:** Validate full flow: User → Backend → Agent → Gemini → Function → Response

**How to test:**
1. Start backend  
2. Call `/chat` or run CLI script  
3. Send example query:  
   `"Score this resume: Python, SQL. Job: Data Analyst"`  
4. Observe final output

**Success criteria:**
- No crashes  
- Function call triggered  
- LLM returns correct final response  
- Repeatable

**Result:**  
[ ] ✅ PASS  
[ ] ❌ FAIL

**Evidence:**  
```text
Paste logs or screenshot here
![tests](tests.png)

If FAIL, why?
[Write here]

Mitigation Plan:
[Write here]

Test 2: Error Handling — API Failure
Purpose: Ensure system handles LLM/provider failures safely

How to test:

Break API key OR disconnect WiFi temporarily

Trigger a request

Observe system behavior

Success criteria:

Error caught

User gets friendly message

System logs error

No crash

Result:
[ ] ✅ PASS
[ ] ❌ FAIL

Evidence:

text
Copy code
Paste error log here
Mitigation Plan:
[Write here]

Test 3: Error Handling — Invalid Input
How to test:

Empty string

Extremely long input (>1000 chars)

Special characters / SQL injection patterns

Success criteria:

App rejects invalid inputs

Clean error messages

No crash

Nothing dangerous forwarded to LLM

Result:
[ ] ✅ PASS
[ ] ❌ FAIL

Evidence:

text
Copy code
Place test results here
Mitigation Plan:
[Write here]

--------------------------------------------
PERFORMANCE TESTS
--------------------------------------------
Test 4: Response Latency
How to test:

Send 5 normal requests

Measure each latency

Compute p50, p95

Success criteria:

p50 < 5s

p95 < 10s

Result:
[ ] ✅ PASS
[ ] ❌ FAIL

Evidence:

Request	Latency (ms)
1	
2	
3	
4	
5	
p50	
p95	

Mitigation Plan:
[Write here]

Test 5: Cost Tracking
Purpose: Ensure tokens + cost logged for each request

Success criteria:

Logs include token counts

Cost formula correct

Average cost computable

Result:
[ ] ✅ PASS
[ ] ❌ FAIL

Evidence:

Request	Input Tokens	Output Tokens	Total	Cost (USD)
1				
2				
3				
Avg				

Mitigation Plan:
[Write here]

--------------------------------------------
INTEGRATION TESTS
--------------------------------------------
Test 6: Database Integration (if applicable)
Result:
[ ] ✅ PASS
[ ] ❌ FAIL
[ ] N/A

Evidence:

text
Copy code
Paste DB query screenshot/log
Mitigation Plan:
[Write here]

Test 7: RAG Retrieval (if applicable)
Result:
[ ] ✅ PASS
[ ] ❌ FAIL
[ ] N/A

Evidence:

text
Copy code
Query: ...
Top Document Score: ...
Retrieved Content:
Mitigation Plan:
[Write here]

Test 8: Function Calling
Purpose: LLM correctly calls:

score_resume

extract_skills

compare_resumes

Success criteria:

Function call triggered

Args correct

Python executes

LLM uses returned JSON in final answer

Result:
[ ] ✅ PASS
[ ] ❌ FAIL

Evidence:

text
Copy code
Function Called: score_resume
Arguments: {...}
Output: {...}
Final LLM Response: ...
Mitigation Plan:
[Write here]

--------------------------------------------
LOGGING & OBSERVABILITY TESTS
--------------------------------------------
Test 9: Structured Logging (JSON)
Success criteria:

Logs are JSON

Include timestamp, request_id, event_type

No sensitive data

Result:
[ ] ✅ PASS
[ ] ❌ FAIL

Evidence:

json
Copy code
{
  "timestamp": "2025-11-26T14:33:00Z",
  "request_id": "req_0a91",
  "event_type": "llm_response",
  "latency_ms": 2400,
  "tokens_used": 182
}
Test 10: Request Tracing
Success criteria:

Same request_id across entire chain

Events appear in proper order

Result:
[ ] ✅ PASS
[ ] ❌ FAIL

Evidence:

text
Copy code
user_input → llm_request → function_call → llm_response → final_output
All using request_id: req_1234
--------------------------------------------
DATA QUALITY TESTS
--------------------------------------------
Test 11: Schema Validation
Success criteria:

Valid instances pass

Invalid instances fail

Required fields enforced

Result:
[ ] ✅ PASS
[ ] ❌ FAIL

Evidence:

text
Copy code
Valid sample: Passed
Missing field sample: Rejected
Wrong type sample: Rejected
Test 12: Data Consistency
Success criteria:

Input text unchanged

Token counts consistent

Cost matches token logs

Result:
[ ] ✅ PASS
[ ] ❌ FAIL

Evidence:

text
Copy code
Token logs match cost logs ✓
Request payload preserved ✓
--------------------------------------------
SECURITY TESTS
--------------------------------------------
Test 13: API Key Protection
Success criteria:

Keys NOT visible

.env not in repo

No keys in logs

Loaded from environment

Result:
[ ] ✅ PASS
[ ] ❌ FAIL

Evidence:

text
Copy code
grep "sk-" logs: no matches
Test 14: Input Sanitization
Success criteria:

HTML removed or escaped

SQL injection blocked

No crashes

Result:
[ ] ✅ PASS
[ ] ❌ FAIL

Evidence:

text
Copy code
<script> → escaped
SQL injection → sanitized
--------------------------------------------
SUMMARY
--------------------------------------------
Total Tests: 14
Passed: ___
Failed: ___
N/A: ___
Pass Rate: ___ %
Critical Failures
Action Items
Priority	Task	Owner	Deadline	Status
Critical				☐
High				☐
Medium				☐

Week 8 Readiness Assessment
 GREEN – Ready

 YELLOW – Needs improvements

 RED – Not ready

Justification:
[Write here]

Sign-off
Completed by:

Name — Date

Name — Date

Name — Date

Instructor Review:
(Signature / Date)

yaml
Copy code

---

If you want, I can also generate:

✅ `design-review-week7.md`  
✅ `event-schemas.md`  
✅ `GRADING_CHECKLIST.md`  
✅ `architecture-week7.md`  
✅ ASCII architecture diagram  
✅ Evidence folder placeholders  
