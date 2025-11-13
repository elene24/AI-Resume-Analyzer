# Lab 6 — Safety Checklist

## API Key Safety
- API key is stored in `.env` (not hardcoded).
- `.env` is included in `.gitignore`.
- Code checks for missing GEMINI_API_KEY and fails safely.

## Data Privacy
- No real resumes or sensitive personal information stored.
- Mock data only for this lab.
- User text is not logged or persisted.

## Input Validation
- All functions use Pydantic models for strict schema validation.
- Invalid input types produce friendly error messages.
- System prevents unsafe execution even if AI produces malformed tool calls.

## Model Safety
- No unsafe operations (file access, system commands, shell execution).
- AI can only call explicitly defined safe functions.
- Function responses are sanitized before being passed back to the LLM.

## Error Handling
- try/except blocks around function execution.
- Graceful fallbacks when LLM returns incomplete arguments.

This system meets the required Level-1 safety standards for Week 6.
