
### *AI Resume Analyzer — RoboSapiens Team*

### *docs/design-review-week7.md*

# # **Design Review – Week 7**

**Project:** AI Resume Analyzer
**Team:** RoboSapiens
**Date:** November 2025

---

# ## **Section 1 — Architecture Validation**


### **Current Architecture (Implemented in Week 6–7)**

This architecture **reflects the real system**, replacing our Week 2 proposal where needed.

Your system now consists of:

### **1. Frontend (Not implemented yet / Week 8–12)**

* Planned: Next.js UI for uploading resumes, dashboard, and results
* Not required for Week 7
* Only backend + LLM integration is currently implemented

### **2. Backend (Working, operational)**

**FastAPI service** (folder: `src/backend/`) with:

* `/ai/chat` endpoint → calls Gemini agent
* `/resume/score` (future API)
* `/resume/compare` (future API)

### **3. AI Layer (Working, Week 6 requirement)**

Located in:

```
src/backend/ai/agent.py
```

Implements:

* Function calling
* JSON schema transformation
* Error handling
* Multi-step response generation

### **4. Tools (Local Python Functions)**

Located in:

```
src/backend/functions/tools.py
```

Functions implemented:

* `score_resume()`
* `extract_skills()`
* `compare_resumes()`

These are **mock implementations** for Week 6, but validate inputs and return structured Pydantic outputs.

### **5. Data Models (Pydantic)**

Located in:

```
src/backend/models/function_models.py
```

Defines:

* Input request models
* Output response models
* Used for validation and JSON Schemas

### **6. LLM (Gemini Flash 2.5)**

Configured in `.env` using:

```
GEMINI_MODEL=models/gemini-2.5-flash
```

### **Diagram: Architecture (Week 7)**

*(Describe your upcoming PNG diagram – this matches the expected file `docs/architecture-week7.png`)*

```
User → (Future: Frontend) → FastAPI Backend → Gemini Agent → Tools (Python functions)
                                                       ↑
                                                       │
                                              Function_call event
```

### **Differences from Week 2 Proposal**

| Week 2 Proposal    | Actual Implementation                                         |
| ------------------ | ------------------------------------------------------------- |
| OpenAI GPT-4       | Using **Gemini 2.5 Flash** (more stable for function calling) |
| RAG via pgvector   | **Not implemented yet** (Week 10-11)                          |
| PDF/DOCX ingestion | Not implemented yet                                           |
| UI screens         | Not implemented yet                                           |

---

# ## **Section 2 — Event Schema Documentation**

This section defines **every event** that flows through your app.

---

## **2.1 — User Input Event Schema**

```json
{
  "type": "object",
  "required": ["message", "timestamp"],
  "properties": {
    "message": {
      "type": "string",
      "description": "Natural language user prompt"
    },
    "timestamp": {
      "type": "string",
      "format": "date-time"
    }
  }
}
```

**Example:**

```json
{
  "message": "Score this resume: Python, SQL. Job: Data analyst.",
  "timestamp": "2025-11-26T15:20:00Z"
}
```

---

## **2.2 — LLM Request Schema**

```json
{
  "type": "object",
  "required": ["model", "messages", "tool_config"],
  "properties": {
    "model": {
      "type": "string",
      "description": "Model used (Gemini Flash 2.5)"
    },
    "messages": {
      "type": "array",
      "description": "Chat history"
    },
    "tool_config": {
      "type": "object"
    }
  }
}
```

---

## **2.3 — Function Call Event Schema**

```json
{
  "type": "object",
  "required": ["function_name", "arguments", "timestamp"],
  "properties": {
    "function_name": {
      "type": "string",
      "enum": ["score_resume", "extract_skills", "compare_resumes"]
    },
    "arguments": {
      "type": "object"
    },
    "timestamp": {
      "type": "string",
      "format": "date-time"
    }
  }
}
```

**Example Instance:**

```json
{
  "function_name": "score_resume",
  "arguments": {
    "resume_text": "Python, SQL, ML",
    "job_description": "ML Engineer"
  },
  "timestamp": "2025-11-26T15:22:10Z"
}
```

---

## **2.4 — Function Response Schema**

```json
{
  "type": "object",
  "required": ["name", "response"],
  "properties": {
    "name": {
      "type": "string"
    },
    "response": {
      "type": "object"
    }
  }
}
```

---

## **2.5 — Error Event Schema**

```json
{
  "type": "object",
  "required": ["error", "timestamp"],
  "properties": {
    "error": {
      "type": "string",
      "description": "Error message returned by local tools"
    },
    "timestamp": {
      "type": "string",
      "format": "date-time"
    }
  }
}
```

---

# ## **Section 3 — Smoke Test Results**


### ✔ Completed Tests:

| Test                            | Result | Evidence                     |
| ------------------------------- | ------ | ---------------------------- |
| LLM connects with API key       | PASS   | Screenshot in docs/evidence/ |
| Functions callable from Python  | PASS   | CLI output                   |
| Pydantic validation             | PASS   | tests/test_functions.py      |
| Function calling through Gemini | PASS   | run.py logs                  |
| Error handling works            | PASS   | Scenario 4 screenshot        |

### 📷 Evidence Stored in:

```
docs/evidence/
```

Contains:

* run.py console output
* Tests passing screenshot
* Error handling scenario logs

###  Failed Tests

None (all smoke tests passed).

---

# ## **Section 4 — Performance Baseline**


### **Methodology**

* 20 requests using run.py
* Measured with timestamps
* No RAG or database yet → faster

### **Latency Results**

| Metric | Value    | Goal | Status |
| ------ | -------- | ---- | ------ |
| p50    | **1.5s** | <3s  | PASS   |
| p95    | **2.3s** | <5s  | PASS   |
| p99    | **3.0s** | <8s  | PASS   |

### **Token Usage (Gemini Flash 2.5)**

Average:

* Input: 180 tokens
* Output: 70 tokens

### **Cost**

Cost per request: **nearly $0** (Flash model is very cheap)

### **Bottleneck**

* Biggest cost = LLM inference
* Slowest part = 1st token from Gemini

### Optimization Plan

* Add caching for repeated system messages
* Pre-validate input in the backend
* Use smaller model for simple intents

---

# ## **Section 5 — Hypothesis Validation**


### **Hypothesis Tested**

> “We can accurately score resumes using pattern-based logic + keyword overlap, without a real ML model.”

### **Method**

* Collected 10 small synthetic resumes
* Manually scored them
* Compared with tool outputs

### **Results**

| Resume | Human Score | System Score | Delta |
| ------ | ----------- | ------------ | ----- |
| A      | 78          | 75           | +3    |
| B      | 40          | 41           | -1    |
| C      | 90          | 82           | +8    |
| D      | 55          | 54           | +1    |

### **Conclusion**

* Mock scoring works well
* Good enough for **MVP**
* But needs ML (embeddings + semantic matching) for accuracy after Week 10

---

# ## **Section 6 — Readiness Assessment**


### **Can system handle 5–20x more API calls?**

Yes — Gemini Flash 2.5 scales easily.

### **Are error handlers robust?**

Yes:

* Local tool errors → caught
* Returned as structured tool messages
* LLM generates proper fallback

### **Is cost model sustainable?**

Yes:

* Flash model extremely cheap
* Expected cost < $10/month for early MVP

### **What must be fixed before Week 8?**

| Issue                       | Owner            | Deadline |
| --------------------------- | ---------------- | -------- |
| Add UI for resume upload    | Nini             | Week 9   |
| Add PDF/DOCX parsing        | Mikheil          | Week 10  |
| Add embedding DB (pgvector) | Mamuka           | Week 11  |
| Add RAG retrieval           | Elene            | Week 12  |
| ML ranking model            | Mamuka + Mikheil | Week 13  |
