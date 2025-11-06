# functions-spec.md

**Team Name:** RoboSapiens  
**Project:** AI Resume Analyzer  
**Date:** 07 Nov 2025

---

## Overview

**Number of Functions:** 3

**Purpose of Function Calling in Our Project:**

Function calling is required so the LLM can trigger backend operations instead of guessing values.  
The AI decides when to request scoring, storage, or retrieval — but our backend performs the actual execution securely.

---

## Function Calling Flow

```
1. User Query → AI receives message
2. AI Decision → Determines if function call needed
3. Function Call → AI generates {"function": "score_resume_against_job", "arguments": {...}}
4. OUR CODE executes → DB / Model / Storage logic
5. Function Result → Returned JSON data to AI
6. AI Response → AI explains result in natural language
```

---

## Function 1: score_resume_against_job

### Purpose
Scores a resume against a job description and returns structured result including strengths, gaps, score, and confidence.

### When To Call
- when user asks “analyze this resume against this job”
- resume fit scoring
- ranking new candidate match

### Parameters

| Parameter | Type | Required | Description |
|----------|-------|----------|-------------|
| resume_text | string | Yes | extracted resume text |
| job_description | string | Yes | job posting text |

### JSON Schema

```json
{
  "name": "score_resume_against_job",
  "description": "Analyze resume text vs job description text and return numeric score and structured strengths/gaps evaluation.",
  "parameters": {
    "type": "object",
    "properties": {
      "resume_text": { "type": "string" },
      "job_description": { "type": "string" }
    },
    "required": ["resume_text", "job_description"]
  }
}
```

---

## Function 2: store_analysis_result

### Purpose
Persist one single analysis result into Postgres.

### When To Call
- after successful resume scoring
- user says “save this result”

### Parameters

| Parameter | Type | Required | Description |
|----------|-------|----------|-------------|
| user_id | string | Yes | owner of result |
| score | integer | Yes | 0-100 |
| strengths | array[string] | Yes | strong skill matches |
| gaps | array[string] | Yes | missing skills |
 
### JSON Schema

```json
{
  "name": "store_analysis_result",
  "description": "Store a previously scored resume result into persistent DB under the user profile.",
  "parameters": {
    "type": "object",
    "properties": {
      "user_id": { "type": "string" },
      "score": { "type": "integer" },
      "strengths": { "type": "array", "items": { "type": "string" } },
      "gaps": { "type": "array", "items": { "type": "string" } }
    },
    "required": ["user_id", "score", "strengths", "gaps"]
  }
}
```

---

## Function 3: retrieve_past_results

### Purpose
Retrieve past scoring results for user.

### Parameters

| Parameter | Type | Required | Description |
|----------|------|----------|-------------|
| user_id | string | Yes | owner id |

### JSON Schema

```json
{
  "name": "retrieve_past_results",
  "description": "Fetch stored resume score results for a specific user from DB.",
  "parameters": {
    "type": "object",
    "properties": { "user_id": { "type": "string" }},
    "required": ["user_id"]
  }
}
```

---

