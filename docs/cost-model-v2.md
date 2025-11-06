# Token Usage & Cost Model (Version 2)

**Project Name:** RoboSapiens Resume Intelligence  
**Team Members:** [ Anna Phartladze, Nini Mikadze, Elene Margalitadze, Mamuka Lomjaria, Mikheil Dumbadze]  
**Date:** Week 4, [07/11/2025]  
**Version:** 2.0

---

## 📊 Executive Summary

**Current Cost Per Query (Week 4 baseline):** ~$0.009/query  
**Projected Monthly Cost (Production Week10+):** ~$12/month (optimized)  
**Optimization Potential:** ~75-90% cost reduction possible  
**Budget Status:** On Track ✅

**Key Insight:**  
Our output tokens (improvement explanation + ATS scoring reasoning) are the main cost driver — reducing that + using GPT-4o-mini for most cases gives massive savings.

---

## 1. Current Baseline (Week 4)

| Component | Tokens | Cost | % of Total |
|-----------|--------|------|------------|
| System Prompt | ~350 | $0.0014 | 22% |
| User Resume Text | ~600 | $0.0024 | 38% |
| Job Description | ~300 | $0.0012 | 19% |
| Output Feedback | ~350 | $0.0030 | 21% |
| **TOTAL** | **1,600 tokens** | **~$0.009/query** | **100%** |

**Week 4 Usage:**
- Avg queries/day: 15
- Total queries this week: ~105  
- Total estimated cost used so far: ~$0.95

---

## 2. Projections (Semester)

### Development Phase (Week 4-9)
- 10-20 queries/day  
- Est. total: **300 - 600 queries**
- Cost: **$3 - $6**

### Production + Demo Phase (Week 10-15)
- 50-100 queries/day  
- Est. total: **1,500 - 3,000 queries**
- Cost (optimized): **$9 - $18**

**Total Semester Projected Spend:**  
**$12 - $24 total** 🎯 under budget

---

## 3. Cost Saving Plan

### A) Model Mix (Huge Savings)
| Model | When used |
|-------|-----------|
| GPT-4o-mini | default analysis (80%) |
| GPT-4o | unclear resume cases (20%) |

→ reduces cost per query ~77%

### B) Prompt Trimming
- shrink system prompt from 350 → 150 tokens  
- force short structured bullet response for feedback  
→ ~35% input/output reduction

### C) Caching
- same resume + same JD re-score should not re-run  
- expected hit rate = 30-40%

→ saves up to 40% extra

### D) Batching (later)
- if user uploads 3 resumes same JD → batch compare in 1 run instead of 3

→ reduces multi resume cost ~50%

---

## 4. Budget Model (Course)

| Category | Allocated |
|----------|-----------|
| AI API | $30 |
| User Testing Incentives | $40 |
| Infrastructure (Railway + Vercel) | $15 |
| Buffer | $15 |
| **Total** | **$100 budget** |

**Expected actual spend:**  
**~$20 max**

---

## 5. Alerts

| Level | Trigger | Action |
|-------|---------|--------|
| Warning | >$3/day | check logs |
| Risk | >$5/day | enforce mini only |
| Critical | >$10/day | freeze testing + emergency optimization |

---

## 6. Tracking Tools

| Tool | Purpose |
|------|---------|
| Google Sheets | cost logging weekly |
| Vercel Analytics | front latency cost correlation |
| Railway Logs | backend / token per request |
| GitHub Issues | cost regression tracking |

---

**Document Version:** 2.0  
**Next Review:** Week 6 after optimizations start rolling

