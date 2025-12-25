# 📘 Case Study — AI Resume Analyzer

## 1. Introduction

Recruitment processes increasingly rely on digital tools, yet resume screening remains a major bottleneck. Recruiters must manually review large volumes of resumes, often under time pressure, leading to inconsistent evaluations and missed qualified candidates. Traditional Applicant Tracking Systems (ATS) rely heavily on keyword matching, which fails to capture semantic relevance, transferable skills, and contextual experience.

The **AI Resume Analyzer** project was developed to address these limitations by applying modern Large Language Model (LLM) techniques to resume evaluation. The system automatically analyzes resumes against a given job description, assigns relevance scores, highlights strengths and weaknesses, and ranks candidates using structured, explainable AI outputs.

This project was built as part of the *Building AI-Powered Applications* course and follows production-oriented engineering practices such as function calling, schema validation, performance evaluation, and cost optimization.

---

## 2. Problem Statement

Recruiters and HR teams face several challenges when screening resumes:

- High volume of applications per role
- Inconsistent evaluation criteria between reviewers
- Overreliance on keyword-based filtering
- Lack of explainability in automated scoring systems
- Time-consuming manual comparison of candidates

These challenges result in inefficiency, bias, and missed talent. The goal of this project was to design a system that provides **objective, structured, and explainable resume analysis**, while remaining fast, cost-efficient, and extensible.

---

## 3. Solution Overview

**AI Resume Analyzer** is a web-based application that allows users to:

- Upload resumes in PDF or DOCX format
- Input a job description
- Automatically score and rank candidates
- Identify strengths, weaknesses, and skill gaps
- Compare multiple resumes for the same role

The system uses **LLM function calling with strict schema validation** to ensure reliable outputs. Unlike traditional ATS tools, the system performs semantic analysis rather than simple keyword matching, resulting in more meaningful candidate evaluation.

---

## 4. System Architecture

### 4.1 High-Level Design

The system follows a modular, client–server architecture:

- **Frontend:** Next.js / React
- **Backend:** FastAPI (Python)
- **Database:** PostgreSQL with pgvector
- **AI Layer:** OpenAI GPT-4 with Gemini fallback
- **Deployment:** Dockerized services

This separation of concerns allows independent development, testing, and scaling of each component.

### 4.2 Design Principles

Key architectural principles include:

- **Modularity:** Clear separation between UI, API, and AI logic
- **Reliability:** Schema validation and multi-model fallback
- **Explainability:** Structured outputs instead of free-text responses
- **Scalability:** Caching and model cascading

Architecture diagrams and explanations are provided in the `docs/` directory.

---

## 5. AI & Function Calling Design

### 5.1 Motivation for Function Calling

Early experiments with free-form LLM responses revealed several issues:

- Inconsistent output formats
- Difficulty validating responses
- Fragile downstream logic

To address this, the AI layer was designed around **function calling**, where the model is constrained to return data that conforms to predefined schemas.

All inputs and outputs are validated using **Pydantic**, ensuring predictable and testable behavior.

---

### 5.2 Implemented AI Functions

#### 5.2.1 `score_resume`

This function evaluates how well a resume matches a job description.

**Outputs include:**
- A numerical relevance score
- Key strengths
- Identified weaknesses
- Actionable improvement suggestions

This function is the foundation for candidate ranking and dashboard display.

---

#### 5.2.2 `extract_skills`

This function extracts structured skill information from resume text.

**Outputs include:**
- Hard skills
- Soft skills
- Technologies and tools

The extracted data improves explainability and enables future analytics features.

---

#### 5.2.3 `compare_resumes`

This function compares two resumes against the same job description and determines which candidate is a stronger match.

This is useful in later-stage hiring decisions where recruiters must choose between top candidates.

---

## 6. Schema Validation & Safety

All AI function inputs and outputs are strictly validated using **Pydantic models**, defined in:

- `models/function_models.py`
- `docs/event-schemas.md`

This approach ensures:

- Consistent response structure
- Early detection of malformed outputs
- Easier debugging and testing
- Safer integration into production workflows

Schema validation proved critical in preventing downstream failures caused by unexpected LLM behavior.

---

## 7. Multi-Model Strategy & Fallback

To improve reliability and control costs, the system implements a **multi-model strategy**:

- **Primary model:** OpenAI GPT-4
- **Fallback model:** Gemini

If the primary model fails, times out, or becomes unavailable, the request is automatically routed to the fallback model without user disruption.

This approach increases system robustness and demonstrates production-grade AI design.

---

## 8. Testing Strategy

### 8.1 Automated Testing

All core AI functions are covered by automated tests using **pytest**.

Test cases include:
- Successful function execution
- Schema validation
- Edge cases
- Error handling paths

**Test location:**  
`src/tests/test_functions.py`

Automated testing ensures that:
- AI outputs remain schema-compliant
- Changes do not break existing functionality
- The system behaves predictably under different inputs

---

## 9. Performance Evaluation (Week 7)

Performance was evaluated under realistic usage conditions using representative prompts.

### 9.1 Baseline Metrics

| Metric | Value |
|------|------|
| p50 latency | 2.4s |
| p95 latency | 4.9s |
| p99 latency | 7.8s |
| Average cost/request | ~$0.0056 |

### 9.2 Bottleneck Analysis

The main performance bottleneck was identified as **LLM inference time**, accounting for approximately 68% of total request latency.

---

## 10. Optimization & Cost Reduction (Lab 9)

To improve performance and reduce operational costs, several optimizations were implemented.

### 10.1 Applied Optimizations

- Result caching for repeated requests
- Model cascading (lighter models for simple tasks)
- Improved logging and error tracking

### 10.2 Optimization Results

| Metric | Before | After |
|------|------|------|
| p95 latency | 4.9s | 2.556s |
| Cost | $0.28 | $0.0168 |
| Cache hit rate | — | 94% |

These improvements significantly increased system efficiency and scalability.

---

## 11. Deployment & Execution

The application can be run locally using two services:

- **Backend:** FastAPI server
- **Frontend:** Next.js development server

Setup and execution steps are documented in:
- `docs/setup.md`
- Project README

The system is fully Docker-compatible, enabling future cloud deployment.

---

## 12. Challenges & Lessons Learned

### 12.1 Technical Challenges

- Designing prompts that consistently produce valid structured outputs
- Balancing latency, cost, and output quality
- Preventing schema-breaking AI responses

### 12.2 Key Lessons

- Function calling dramatically improves LLM reliability
- Schema validation is essential for production AI systems
- Caching and cascading are critical for cost control
- AI applications must be engineered, not just prompted

---

## 13. Future Work

Planned enhancements include:

- Bias and fairness evaluation
- Multilingual resume support
- Recruiter feedback loops
- Advanced analytics dashboards
- Full production deployment with monitoring

---

## 14. Conclusion

The **AI Resume Analyzer** demonstrates how Large Language Models can be integrated into real-world software systems using modern engineering practices. By combining function calling, schema validation, performance evaluation, and optimization techniques, the project moves beyond a prototype and toward a production-ready AI application.

The system provides a scalable, explainable, and efficient solution for resume screening and establishes a strong foundation for future development.
