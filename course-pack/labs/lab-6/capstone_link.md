# Lab 6 — Capstone Project Link

## Project: AI Resume Analyzer
The Lab 6 function-calling implementation directly supports the capstone's core functionality: automatically analyzing and scoring resumes.

## Functions Carried Forward Into Capstone
- `score_resume(resume_text, job_description)`  
  This is the core scoring mechanism used to rank candidates.

## Next Steps for Week 7
- Implement additional functions:
  - `extract_text_from_resume(file_path)`
  - `rank_candidates(candidates, job_description)`
- Add database integration (PostgreSQL + pgvector)
- Build resume upload UI in frontend
- Connect FastAPI backend endpoint to the existing Gemini router

## Why This Matters
This lab established the main backbone of the AI interaction pipeline:
User → Gemini → Function Call → Pydantic Output → Gemini → User

Everything built in Lab 6 becomes part of the final working system.
