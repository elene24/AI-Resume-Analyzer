# Agent Implementation Plan  
AI Resume Analyzer – (Hypothetical Future Agent Version)

This document outlines how an **agent-based architecture** *would* work for the AI Resume Analyzer if we ever choose to extend the system from simple function-calling to a more autonomous AI agent.

---

# 1. Agent Design

## Use Case

### **What problem does this agent solve?**

The agent helps recruiters automatically **analyze**, **compare**, and **rank** large batches of resumes by:

- extracting job requirements  
- scoring each resume  
- iteratively improving evaluations  
- asking clarifying questions if information is missing  
- generating structured reports  

### Why does this need an agent (vs. simple function)?

While the current MVP uses direct function calling, a future agent would be useful because:

- Recruiters may upload *many* resumes → agent must iteratively score and compare each.  
- The agent might need to **re-score** resumes after detecting missing or conflicting information.  
- Some jobs require multi-step reasoning:  
  e.g., *“Rank candidates by leadership potential AND technical depth.”*  
- The agent may need dynamic workflows:
  - extract skills → detect missing data → re-evaluate → generate ranking → produce report.

---

# Target Users

### **Who will use this agent?**

- Recruiters  
- HR managers  
- Hiring teams  
- Startup founders  
- Job matching platforms  

### Typical Requests

1. "Evaluate 25 resumes for this Data Analyst role and rank them strongest to weakest."  
2. "Identify missing skills in each resume compared to the job description."  
3. "Generate a hiring recommendation with reasoning."

---

# Agent Flow

## **ReAct Loop Behavior**

### 1. Reason
The agent decides:

- Should it extract skills first?  
- Do we need to score each resume?  
- Is a comparison needed?  
- Is information missing (e.g., resume lacks education section)?  

### 2. Act
The agent calls tools:

- `extract_skills`  
- `score_resume`  
- `compare_resumes`  
- `generate_report`  

### 3. Observe
It checks:

- Did the score make sense?  
- Are there missing job requirements?  
- Do two resumes conflict in ranking?  

### 4. Repeat
The agent repeats the loop until:

- All resumes are scored  
- Ranking is complete  
- A report can be generated  

## Exit Conditions

### **Success**
- All resumes evaluated  
- Final ranking produced  
- Report generated  

### **Failure**
- API failure  
- Model loops  
- Missing data that cannot be resolved  

### **Max iterations**
- **5 iterations** to prevent infinite loops  

---

# 2. Tool Inventory

Below are your **three core tools**.

---

## Tool 1: Extract Skills

**Function Name:** `extract_skills`

**Description:**  
"Extract hard skills, soft skills, and relevant technologies from a resume."

**Parameters:**
```json
{
  "type": "object",
  "properties": {
    "resume_text": {
      "type": "string",
      "description": "Full text of the resume"
    }
  },
  "required": ["resume_text"]
}
```

**Returns:**
```json
{
  "status": "success",
  "hard_skills": ["Python", "SQL"],
  "soft_skills": ["Teamwork"],
  "technologies": ["AWS"]
}
```

**Authorization:** read  
**Timeout:** 5s  
**Reason:** LLM extraction is moderately fast.

---

## Tool 2: Score Resume

**Function Name:** `score_resume`

**Description:**  
"Compute a job relevance score and identify strengths, weaknesses, and suggestions."

**Parameters:**
```json
{
  "type": "object",
  "properties": {
    "resume_text": {
      "type": "string",
      "description": "Resume content"
    },
    "job_description": {
      "type": "string",
      "description": "Target job description"
    }
  },
  "required": ["resume_text", "job_description"]
}
```

**Returns:**
```json
{
  "score": 82.5,
  "strengths": ["Python", "Data Cleaning"],
  "weaknesses": ["No ML experience"],
  "suggestions": ["Add ML projects to resume"]
}
```

**Authorization:** read  
**Timeout:** 7s  
**Reason:** More reasoning required.

---

## Tool 3: Compare Resumes

**Function Name:** `compare_resumes`

**Description:**  
"Given two resumes and a job description, choose the stronger candidate."

**Parameters:**
```json
{
  "type": "object",
  "properties": {
    "resume_a": { "type": "string" },
    "resume_b": { "type": "string" },
    "job_description": { "type": "string" }
  },
  "required": ["resume_a", "resume_b", "job_description"]
}
```

**Returns:**
```json
{
  "better_candidate": "resume_a",
  "reasoning": "Resume A has stronger SQL and analysis experience"
}
```

**Authorization:** read  
**Timeout:** 10s  
**Reason:** Requires analysis & reasoning across both documents.

---

# 3. Safety Requirements

## Authorization Matrix

| Tool | Permission | Justification |
|------|------------|---------------|
| extract_skills | read | Only parses text |
| score_resume | read | No database writes |
| compare_resumes | read | Pure analysis |

---

## Input Validation Rules

### extract_skills
- resume_text: string, min 20 chars, max 200k chars  

### score_resume
- both inputs must be text  
- reject HTML, scripts, binary data  

### compare_resumes
- both resumes must be valid text  
- job description cannot be empty  

---

## Cost Limits

- Per-request limit: **$1.00**  
- Daily per-user limit: **$5.00**  
- Alert threshold: **80%**  

---

## Timeout Strategy

| Operation | Timeout | Reason |
|-----------|---------|--------|
| LLM calls | 30s | Worst-case scenario |
| Skill extraction | 5s | Medium complexity |
| Resume scoring | 7s | More reasoning |
| Resume comparison | 10s | Multi-document reasoning |

---

# 4. Failure Scenarios

---

## Scenario 1: LLM API Failure

**Trigger:** Network error, rate limit, or timeout  
**Detection:** Exception from API wrapper  
**Handling:**  
- Retry with exponential backoff  
- After 3 failures → fallback error  
**User Impact:** Small delay → graceful error  
**Fallback:** "Unable to analyze resume right now."

---

## Scenario 2: Max Iterations Reached

**Trigger:** Agent loops without producing a result  
**Detection:** iteration counter hits 5  
**Handling:**  
- Stop immediately  
- Return partial results  
**User Impact:**  
"I couldn't complete your request within the time limit."  
**Fallback:** Partial scores only  

---

## Scenario 3: Invalid Resume Format

**Trigger:** User uploads image or corrupted file  
**Detection:** Pydantic validation fail  
**Handling:**  
- Reject input  
- Ask user to upload a valid resume  
**User Impact:** Helpful guidance  
**Fallback:** None  

---

## Scenario 4: Circuit Breaker Open

**Trigger:** 5 consecutive failures in scoring  
**Detection:** breaker state = OPEN  
**Handling:**  
- Skip tool  
- Return cached/partial results  
**User Impact:**  
"Resume scoring temporarily unavailable."  
**Fallback:** Provide minimal skill extraction only  

---

## Scenario 5: Cost Limit Exceeded

**Trigger:** Evaluating many resumes exceeds $1 limit  
**Handling:**  
- Abort scoring  
- Return partial results  
**User Impact:**  
"Request exceeded processing budget."  

---

# 5. Implementation Checklist

### Phase 1: Agent Core
- [ ] ReAct loop  
- [ ] Conversation history  
- [ ] Tool execution  

### Phase 2: Failure Handling
- [ ] Timeouts  
- [ ] Retry with backoff  
- [ ] Circuit breakers  
- [ ] Graceful degradation  

### Phase 3: Safety Features
- [ ] Authorization checks  
- [ ] Input validation (Pydantic)  
- [ ] Audit logs  
- [ ] Cost tracking  

### Phase 4: Testing
- [ ] Max iteration test  
- [ ] Timeout test  
- [ ] Retry logic test  
- [ ] Circuit breaker test  
- [ ] Authorization test  
- [ ] Cost limit test  
- [ ] Audit log test  

### Phase 5: Documentation
- [ ] README updates  
- [ ] Safety documentation  
- [ ] Failure scenarios  

---

# 6. Success Metrics

| Metric | Goal |
|--------|------|
| Success rate | > 90% |
| Average latency | < 5s |
| Cost per request | < $0.50 |
| Error rate | < 10% |

Measurement through:
- audit logs  
- error counters  
- latency metrics  
- cost accumulation  

---

# Notes

Although the MVP uses **direct function calling**, this design shows how an agent could be added for **future capabilities** such as:

- multi-resume batch reasoning  
- interactive candidate evaluation  
- autonomous improvement loops  
- complex HR workflows  
