# SmartHire AI – Feature Roadmap

**Project Name:** SmartHire AI – Resume Analyzer
**Team Name:** RoboSapiens
**Date:** Week 4, November 2025
**Generated Using:** 20-Pillar Design System + Feature Prioritization Framework

---

## 📋 Executive Summary

**Total Features Explored:** 82 features across 8 strategic pillars
**MVP Features Selected:** 14 features for Week 15 demo
**Future Roadmap:** 60+ features for post-course development

**Key Insight:**

> Trust, accuracy, and transparency matter far more to recruiters than advanced analytics or fancy UI. The 20-Pillar Design System showed that improving *matching accuracy* and *explainability* provides more value than adding complex features like candidate clustering or multi-language support.

---

## 🎯 Selected Design Pillars

From the AI-generated 20-pillar system, the following 8 pillars were selected as the most relevant for an AI-powered resume analysis platform:

| # | Design Pillar                             | Why Selected                                    | Priority    |
| - | ----------------------------------------- | ----------------------------------------------- | ----------- |
| 1 | Core Matching Workflow                    | The heart of the product is resume–job matching | 🔴 Critical |
| 2 | Trust, Explainability & Transparency      | Recruiters will not rely on black-box scoring   | 🔴 Critical |
| 3 | Data Quality, Error Handling & Validation | Poor parsing destroys scoring accuracy          | 🔴 Critical |
| 4 | Recruiter Experience & UI                 | Recruiters need fast, intuitive tools           | 🟡 High     |
| 5 | Performance & Scalability                 | Must handle multiple resumes quickly            | 🟡 High     |
| 6 | Data Export & Reporting                   | Recruiters require shareable outputs            | 🟡 High     |
| 7 | Candidate Insights & Intelligence         | Adds value beyond raw score                     | 🟢 Medium   |
| 8 | Security & Privacy                        | Contains sensitive candidate data               | 🟢 Medium   |

**Pillars intentionally excluded:**

* Collaboration tools (team workflows out of scope)
* Multilingual resume parsing (future phase)
* HRIS integration (too complex for MVP)
* Gamification (not aligned with professional workflow)

---

## 🔧 Complete Feature Matrix

### **Pillar 1: Core Matching Workflow**

**Goal:** Make resume-to-job matching accurate, fast, and consistent.

| #    | Feature                            | Description                | Priority | Effort | Value  | Status |
| ---- | ---------------------------------- | -------------------------- | -------- | ------ | ------ | ------ |
| 1.1  | Resume Upload                      | Upload PDF/DOCX/TXT        | P1       | S      | High   | MVP W5 |
| 1.2  | Job Description Upload             | Paste or upload JD         | P1       | S      | High   | MVP W5 |
| 1.3  | Resume Parsing Engine              | Extract text accurately    | P1       | M      | High   | MVP W6 |
| 1.4  | Job Parsing Engine                 | Normalize job requirements | P1       | M      | High   | MVP W6 |
| 1.5  | TF-IDF Matching                    | Baseline similarity score  | P1       | S      | High   | MVP W6 |
| 1.6  | Embedding Matching (OpenAI)        | Semantic similarity        | P2       | M      | High   | Future |
| 1.7  | Hybrid Score (TF-IDF + Embeddings) | Combine signals            | P3       | L      | High   | Future |
| 1.8  | Resume Rank List                   | Show ranked candidates     | P1       | S      | High   | MVP W7 |
| 1.9  | JD-Resume Highlight Map            | Highlight matched skills   | P2       | M      | Medium | Future |
| 1.10 | Keyword Gap Analysis               | Missing required skills    | P2       | M      | Medium | Future |

---

### **Pillar 2: Trust, Explainability & Transparency**

**Goal:** Recruiters need to understand *why* a candidate got a specific score.

| #   | Feature                       | Description                                         | P  | Effort | Value  |        |
| --- | ----------------------------- | --------------------------------------------------- | -- | ------ | ------ | ------ |
| 2.1 | Score Breakdown               | Weight per category (skills, experience, education) | P1 | S      | High   | MVP W7 |
| 2.2 | Highlight Matching Keywords   | Visual match indicators                             | P1 | M      | High   | MVP W7 |
| 2.3 | Explainability Panel          | "Why this score?" section                           | P2 | M      | High   | Future |
| 2.4 | Confidence Score              | Confidence in parsing accuracy                      | P2 | M      | Medium | Future |
| 2.5 | Parsing Reliability Indicator | Flags low-quality resumes                           | P1 | S      | Medium | MVP W7 |
| 2.6 | Field-Level Confidence        | Confidence for each extracted field                 | P3 | L      | Medium | Future |
| 2.7 | Transparent Model Selection   | Show which model used                               | P3 | S      | Low    | Cut    |

---

### **Pillar 3: Data Quality, Error Handling & Validation**

**Goal:** Prevent incorrect parsing and ensure data integrity.

| #   | Feature                       | Description                         | Priority | Effort | Value  |
| --- | ----------------------------- | ----------------------------------- | -------- | ------ | ------ |
| 3.1 | File Validation               | Check format/size before upload     | P1       | S      | High   |
| 3.2 | OCR Backup (If Parsing Fails) | Extract text fallback               | P2       | M      | Medium |
| 3.3 | Duplicate Resume Detection    | Prevent duplicate scoring           | P2       | M      | Medium |
| 3.4 | Missing Section Alerts        | "Resume missing experience section" | P1       | S      | Medium |
| 3.5 | Error Messaging               | Clear, user-friendly messages       | P1       | S      | High   |
| 3.6 | Retry Parsing Pipeline        | Auto-retry on failure               | P2       | M      | Medium |

---

### **Pillar 4: Recruiter Experience & UI**

**Goal:** Clean, usable, professional UI suited for hiring workflows.

| #   | Feature              | Description                          | Priority | Effort | Value  |
| --- | -------------------- | ------------------------------------ | -------- | ------ | ------ |
| 4.1 | Clean Dashboard      | View all uploaded resumes            | P1       | M      | High   |
| 4.2 | Resume Detail Page   | Full parsed resume + score breakdown | P1       | M      | High   |
| 4.3 | Sorting & Filtering  | Sort by score, skills, experience    | P2       | M      | High   |
| 4.4 | Drag-and-Drop Upload | Fast multi-upload                    | P2       | S      | Medium |
| 4.5 | Pagination/Search    | Find candidate quickly               | P3       | M      | Medium |
| 4.6 | Recruiter Notes      | Add notes to candidates              | P3       | M      | Medium |

---

### **Pillar 5: Performance & Scalability**

**Goal:** Fast scoring and low latency for recruiter workflows.

| #   | Feature                    | Description                         | Priority | Effort | Value  |
| --- | -------------------------- | ----------------------------------- | -------- | ------ | ------ |
| 5.1 | Parallel Resume Processing | Speed up batch scoring              | P2       | L      | High   |
| 5.2 | Embedding Caching          | Reduce cost & latency               | P2       | M      | High   |
| 5.3 | Vector Store (FAISS)       | Store embeddings for instant recall | P3       | L      | High   |
| 5.4 | Database Indexing          | Improve query speed                 | P1       | S      | Medium |
| 5.5 | CDN for Static Files       | Faster load time                    | P1       | S      | Medium |

---

### **Pillar 6: Reporting & Exporting**

**Goal:** Allow recruiters to easily share and export results.

| #   | Feature                      | Description                    | Priority | Effort | Value  |
| --- | ---------------------------- | ------------------------------ | -------- | ------ | ------ |
| 6.1 | CSV Export of Ranked Results | Export list with scores        | P1       | M      | High   |
| 6.2 | PDF Candidate Report         | Printable report per candidate | P2       | M      | Medium |
| 6.3 | Export Score Breakdown       | Include match explanations     | P2       | M      | Medium |
| 6.4 | Bulk Report Export           | Export all candidates          | P3       | L      | Medium |

---

### **Pillar 7: Candidate Insights & Intelligence**

**Goal:** Provide deeper insights beyond raw similarity.

| #   | Feature                    | Description                           | Priority | Effort | Value  |
| --- | -------------------------- | ------------------------------------- | -------- | ------ | ------ |
| 7.1 | Skill Clustering           | Identify groups of similar candidates | P3       | L      | High   |
| 7.2 | Experience Level Detection | Junior/Mid/Senior classification      | P2       | M      | Medium |
| 7.3 | Education Quality Scoring  | Rank schools/degree value             | P3       | M      | Medium |
| 7.4 | Soft Skill Detection       | Leadership/communication signals      | P3       | L      | Medium |
| 7.5 | Role Fit Breakdown         | Fit score per requirement             | P2       | M      | High   |

---

### **Pillar 8: Security, Privacy & Compliance**

**Goal:** Protect sensitive personal data.

| #   | Feature              | Description              | Priority | Effort | Value  |
| --- | -------------------- | ------------------------ | -------- | ------ | ------ |
| 8.1 | Data Deletion Policy | Auto-delete after X days | P1       | S      | High   |
| 8.2 | Encrypted Storage    | Encrypt at rest          | P1       | M      | High   |
| 8.3 | Secure File Upload   | Virus scan + validation  | P2       | M      | Medium |
| 8.4 | Admin Audit Logs     | Track access             | P3       | L      | Medium |
| 8.5 | User Consent Prompt  | Legal compliance         | P1       | S      | High   |

---

## ✅ MVP Feature Set (Week 15 Demo)

These **14 features** form the core working SmartHire AI MVP:

### **Core Matching (Pillar 1)**

* ✅ 1.1 Resume Upload
* ✅ 1.2 Job Description Upload
* ✅ 1.3 Resume Parsing Engine
* ✅ 1.4 Job Parsing Engine
* ✅ 1.5 TF-IDF Similarity Score
* ✅ 1.8 Ranked Candidate List

### **Trust & Transparency (Pillar 2)**

* ✅ 2.1 Score Breakdown
* ✅ 2.2 Highlight Matching Keywords
* ✅ 2.5 Parsing Reliability Indicator

### **Error Handling (Pillar 3)**

* ✅ 3.1 File Validation
* ✅ 3.4 Missing Section Alerts
* ✅ 3.5 Human-Readable Error Messages

### **UI & Recruiter Workflow (Pillar 4)**

* ✅ 4.1 Dashboard
* ✅ 4.2 Resume Detail Page

### **Reporting (Pillar 6)**

* ✅ 6.1 CSV Export

---

## 📊 Priority Matrix

### ✅ High Impact / Low Effort (Build First)

* 1.1 Resume Upload
* 1.2 JD Upload
* 3.1 File Validation
* 3.5 Clear Errors
* 2.5 Parsing Reliability Tag

### ✅ High Impact / High Effort (Plan Carefully)

* 1.3 Resume Parsing
* 1.4 JD Parsing
* 2.2 Keyword Highlights
* 6.1 CSV Export

### ✅ Low Impact / Low Effort (If Ahead of Schedule)

* 4.4 Drag-and-Drop Upload
* 4.6 Recruiter Notes

### ❌ Low Impact / High Effort (Cut for MVP)

* 7.1 Skill Clustering
* 7.4 Soft Skill Detection
* 6.4 Bulk Export
* 3.6 Retry Pipeline

---

## 🗓️ Implementation Timeline (Weeks 4–15)

| Week | Focus                               | Features      |
| ---- | ----------------------------------- | ------------- |
| 4    | Architecture + Roadmap Finalization | This document |
| 5    | Upload + Basic UI                   | 1.1, 1.2, 4.1 |
| 6    | Parsing Pipeline                    | 1.3, 1.4, 3   |

