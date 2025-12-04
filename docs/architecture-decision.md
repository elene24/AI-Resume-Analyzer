# Architecture Decision — Path B: Direct Function Calling

## 🧠 Project: AI Resume Analyzer  
A system that evaluates resumes against job descriptions using structured AI pipelines.

---

# 🎯 Decision Summary

We choose **Direct Function Calling (Path B)** instead of an **AI agent (ReAct loop)**.

Reason:  
Our resume analysis workflow is **predictable**, **fixed**, and **does not require dynamic tool selection**.

---

# 🧩 Why Direct Function Calling Fits Our Project

The AI Resume Analyzer always executes the same deterministic sequence:

1. `extract_job_requirements(job_description)`
2. `analyze_resume(resume_text)`
3. `score_resume_against_job(job_profile, resume_profile)`
4. `format_resume_report(score_result)`

This pipeline:

- NEVER changes  
- NEVER requires multi-step reasoning  
- NEVER branches based on user input  
- ALWAYS uses the same 4 functions  

Therefore, an LLM agent would add **unnecessary cost, latency, and complexity**.

---

# ✔ Benefits of Direct Function Calling

### ✅ 1. Lower Cost
Agents often require **5–15 LLM calls** per request.  
Direct calls require **1–2 model calls**, reducing cost by **70–90%**.

### ✅ 2. Higher Reliability
No unpredictable agent loops → fewer failures.

### ✅ 3. Easier to Test
Each function is isolated and validated with Pydantic schemas.

### ✅ 4. Clear Execution Order
Unlike agents, execution does not depend on model-generated reasoning.

### ✅ 5. Faster Responses
Avoids the extra reasoning latency of ReAct-based agents.

---

# ⚠️ Trade-offs

### ➕ Advantages
- Predictable execution  
- Strong observability  
- Low variance in latency  
- Safe and simple to secure  

### ➖ Disadvantages
- No adaptive multi-step reasoning  
- Cannot autonomously select new tools  
- Limited to predefined workflows  

For our resume-scoring system, these disadvantages do **not** matter.

---

# 🔮 When We *Might* Need an Agent in the Future

We may revisit this decision if we add capabilities such as:

- Multi-stage interview simulation  
- User queries requiring reasoning chains  
- Dynamic selection of tools (e.g., job market scraping, profile enrichment)  
- Research-like tasks with unknown steps  

As of Week 8, no such needs exist.

---

# 🏁 Final Conclusion

Direct Function Calling (Path B) is the **correct architecture** for AI Resume Analyzer because:

- The workflow is fixed and deterministic  
- Agent reasoning does not improve outcomes  
- Costs must remain low for resume batch processing  
- Safety and reliability are easier to enforce  

This decision enables a **fast**, **predictable**, **safe**, and **scalable** system.

