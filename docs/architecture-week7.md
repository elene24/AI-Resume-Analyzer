
---

# 3. Component Descriptions

### **Frontend (Next.js)**
- Provides UI to upload resumes (PDF/DOCX)
- Sends requests to FastAPI
- Renders structured AI output

### **Backend API (FastAPI)**
- Endpoints:
  - `POST /score`
  - `POST /skills`
  - `POST /compare`
- Validates input
- Sends user message to agent.py

### **AI Orchestrator (agent.py)**
- Uses `google.generativeai`
- Sends:
  - Tools schema
  - User message
- Receives:
  - Direct AI text OR
  - Function call instructions
- If function call → executes local Python tool

### **Tools Layer (tools.py)**
Responsible for Week 6 functions:

| Function | Purpose |
|---------|----------|
| `score_resume()` | Match score + strengths/weaknesses |
| `extract_skills()` | Extract hard/soft skills |
| `compare_resumes()` | Compare two candidates |

### **Pydantic Models**
- Enforce strict structure
- Validate before execution
- Provide JSON schema for Gemini

### **Database / RAG Subsystem (Later Weeks)**
Not used in Week 6.
Will store embeddings and do ranking.

---

# 4. Changes From Week 2 Proposal

| Area | Week 2 Proposal | Week 7 Actual | Reason |
|------|------------------|----------------|--------|
| AI Provider | OpenAI GPT-4 | Gemini 2.5 Flash | Faster + cheaper |
| Function Execution | LLM reasoning only | Proper function calling implemented | Required for Week 6 |
| RAG | Planned | Not yet implemented | Scheduled for Week 9 |
| Architecture | High-level only | Fully validated + operational | Implementation complete |
| Error Handling | Basic fallback | Full function-call-safe handler | Stable orchestration |

---

# 5. Data Flow Summary

### **User Flow**
1. User uploads resume + job description
2. Frontend sends POST to backend
3. FastAPI sends string prompt → agent.py
4. agent.py calls Gemini
5. Gemini decides: normal text OR function_call
6. If function_call:
   - agent.py validates arguments with Pydantic
   - executes Python function
   - sends result back to Gemini
7. Gemini returns final answer
8. Frontend displays structured evaluation

---

# 6. Notes for Future Development

Planned upgrades:
- RAG-backed skills extraction
- Ranking across large datasets
- Multi-resume batch processing
- Caching for cost reduction
- Frontend "Resume Dashboard" UI

---

# End of Document
