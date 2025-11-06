# Prioritized Backlog (Version 2)

**Project Name:** RoboSapiens Resume Intelligence  
**Last Updated:** Week 4, Nov 2025  
**Sprint:** Week 4 of 15

---

## 📋 Backlog Overview

**Total Issues:** 14  
**P1 (Must Have):** 6 issues  
**P2 (Should Have):** 5 issues  
**P3 (Nice to Have):** 3 issues  
**Completed:** 0 issues

**Current Sprint Focus:** Core resume analysis → JSON structured output → scoring rubric alignment

---

## 🔴 Priority 1: Critical Path (Must Have for MVP)

### Issue #1: Upload Resume UI + File Validation

**Status:** 🔵 To Do  
**Assigned:** Anna  
**Due:** Week 5  
**Effort:** Medium

**User Story:**  
> As a job applicant, I want to upload my resume easily so that the AI can analyze it.

**Why P1:** Nothing can function without input ingestion.

**Acceptance Criteria:**
- [ ] Accepts PDF/DOCX only
- [ ] Rejects >10MB
- [ ] Clear error message for invalid format

**Technical Requirements:**
- React upload component
- MIME verification

**Definition of Done:**
- Code in main
- Tested in staging
- Works mobile + web

**Dependencies:** None

---

### Issue #2: Resume → AI JSON Structured Parsing (Core extraction)

**Status:** 🔵 To Do  
**Assigned:** Anna  
**Due:** Week 6  
**Effort:** Large

**User Story:**  
> As a user, I want AI to extract structured key resume fields so I can get automated feedback.

**Why P1:** This is our core value output.

**Acceptance Criteria:**
- [ ] Extract: Name / Email / Education / Experience / Skills
- [ ] Return strict JSON schema
- [ ] Confidence score included

**Technical Requirements:**
- GPT-4o-mini default model
- JSON schema enforcement

**Definition of Done:**
- Unit tests for 10 sample resumes
- JSON schema validation passes

**Dependencies:** Issue #1

---

### Issue #3: Resume Score & Rubric Engine (ATS score)

**Status:** 🔵 To Do  
**Assigned:** TBD  
**Due:** Week 7  
**Effort:** Medium

**User Story:**  
> As a user, I want a resume score so I can understand where I stand competitively.

**Why P1:** Required for demo value.

**Acceptance Criteria:**
- [ ] Score 0-100
- [ ] Shows breakdown (skills, clarity, ATS friendliness)
- [ ] Explainable scoring

**Technical Requirements:**
- Heuristic scoring + AI enhancement

**Definition of Done:**
- Regression tested with 10 golden resumes

**Dependencies:** Issue #2

---

### Issue #4: Feedback Generation + Improvement Suggestions

**Status:** 🔵 To Do  
**Assigned:** TBD  
**Due:** Week 8  
**Effort:** Large

**User Story:**  
> As a user, I want improvement suggestions so I know exactly what to fix.

**Why P1:** Without suggestions the value is incomplete.

**Acceptance Criteria:**
- [ ] <500 tokens output max
- [ ] Written reading level B2 English
- [ ] Clear actionable bullet feedback

**Dependencies:** Issue #3

---

### Issue #5: Save Analysis to DB under user account

**Status:** 🔵 To Do  
**Assigned:** TBD  
**Due:** Week 8  
**Effort:** Medium

**User Story:**  
> As a returning user, I want to store past resume analyses so I can compare progress.

**Acceptance Criteria:**
- [ ] DB entry for each resume
- [ ] Retrieve list by user
- [ ] Delete supported

**Dependencies:** Auth available

---

### Issue #6: Model Cost Optimization Layer (Mini → Full fallback)

**Status:** 🔵 To Do  
**Assigned:** TBD  
**Due:** Week 9  
**Effort:** Medium

**User Story:**  
> As system owner, I want cheap and fast evaluation so that we don’t burn full model cost.

**Acceptance Criteria:**
- [ ] >70% calls mini model
- [ ] <3 seconds P95 latency

**Dependencies:** Issue #2

---

## 🟡 Priority 2: Enhanced Features (Should Have)

### Issue #7: Keyword extraction per role type (PM, SWE, Data)
### Issue #8: Job posting → resume match %
### Issue #9: LinkedIn import → parse
### Issue #10: Auto rewrite bullet statements
### Issue #11: Grammar quality grade

(all same format short, but included lower priority)

---

## 🟢 Priority 3: Nice-to-Have (Could Have)

| Issue | Description | Why P3 |
|-------|-------------|--------|
| #12 | Export improved resume to DOCX | not necessary for MVP |
| #13 | Cover letter generator | stretch feature |
| #14 | Multi-language resume scoring | future growth feature |

---

## 🚫 Rejected Features

- Recruiter messaging bot → out of scope
- Auto job application → risky + not allowed in most platforms

---

## 📅 Sprint Timeline

| Week | Issues Target |
|------|--------------|
| Week 4 | #1 + #2 planning |
| Week 5 | #1 |
| Week 6 | #2 |
| Week 7 | #3 |
| Week 8 | #4 + #5 |
| Week 9 | #6 |
| Week 10 | User testing + refinements |
| Week 11 | Safety |
| Week 12 | Polish |
| Week 13 | Integration |
| Week 14 | Instrumentation |
| Week 15 | Demo finalization |


