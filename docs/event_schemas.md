# Event Schemas – AI Resume Analyzer

This document defines ALL event schemas used in the system.

---

## 1. User Input Event

```json
{
  "type": "object",
  "required": ["request_id", "timestamp", "user_message"],
  "properties": {
    "request_id": { "type": "string" },
    "timestamp": { "type": "string", "format": "date-time" },
    "user_message": { "type": "string" }
  }
}
{
  "request_id": "req_123",
  "timestamp": "2025-11-26T14:22:15Z",
  "user_message": "Score this resume: Python, SQL. Job: Data Analyst."
}
{
  "type": "object",
  "required": ["request_id", "timestamp", "model", "prompt_tokens"],
  "properties": {
    "request_id": { "type": "string" },
    "timestamp": { "type": "string", "format": "date-time" },
    "model": { "type": "string" },
    "prompt_tokens": { "type": "number" }
  }
}
{
  "type": "object",
  "required": ["request_id", "timestamp", "response_tokens", "total_tokens"],
  "properties": {
    "request_id": { "type": "string" },
    "timestamp": { "type": "string" },
    "response_tokens": { "type": "number" },
    "total_tokens": { "type": "number" },
    "cost_usd": { "type": "number" }
  }
}
{
  "type": "object",
  "required": ["function_name", "arguments", "timestamp"],
  "properties": {
    "function_name": { "type": "string" },
    "arguments": { "type": "object" },
    "timestamp": { "type": "string", "format": "date-time" },
    "request_id": { "type": "string" }
  }
}
{
  "type": "object",
  "required": ["function_name", "response", "timestamp"],
  "properties": {
    "function_name": { "type": "string" },
    "response": { "type": "object" },
    "timestamp": { "type": "string" },
    "request_id": { "type": "string" }
  }
}
{
  "type": "object",
  "required": ["error", "timestamp", "request_id"],
  "properties": {
    "error": { "type": "string" },
    "timestamp": { "type": "string" },
    "request_id": { "type": "string" },
    "error_type": { "type": "string" }
  }
}
