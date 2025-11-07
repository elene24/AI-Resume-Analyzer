
# Architecture Diagram & Explanation — RoboSapiens Resume Intelligence
**Version:** 2.0 (Updated Week 4)  
**Date:** 2025-11-06

---

## 📐 Architecture Diagram
![Architecture v2](architecture-v2-2.png)

Required elements covered:
- Components: Frontend, Backend, Resume Parser, Matching & Scoring, AI Orchestrator, DB, Object Storage, Cache (planned), Monitoring, Auth.
- Data flows: upload, parse, store, score, respond; arrows annotated in the PNG.
- Versions: listed in the legend and in each box.
- External dependencies: OpenAI, Clerk, Cloudinary/S3, optional JD import.
- Security boundary: dashed rectangle around server-side components.
- Latency targets: annotated near edges and in the legend; end‑to‑end P95 < 4.0s.

---

## 🏗️ Component Descriptions

### 1) Frontend
- **Tech:** React 18.2 + Vite 5 (Node 18), deployed on **Vercel**.
- **Purpose:** Candidate and recruiter UI for uploading resumes (PDF/PNG), pasting job descriptions, viewing scores, and exportable feedback.
- **Responsibilities:**
  - Form validation (file type/size), optimistic UI states.
  - Calls Backend API with **Bearer JWT** from Clerk.
  - Client-side caching of last 5 results (sessionStorage).
  - Error toasts and retry buttons.
- **Notables:** Uses React Query for request lifecycle; ErrorBoundary to prevent full-page crashes.

### 2) Backend API
- **Tech:** FastAPI 0.104, Python 3.11; deployed on **Railway**.
- **Purpose:** Auth verify, request orchestration, input sanitation, rate limiting, persistence, and AI orchestration.
- **Endpoints (auth: Bearer JWT):**
  - `POST /api/resumes` — upload resume (PDF/PNG).  
  - `POST /api/score` — body: {resume_id|text, job_description} → returns score + feedback.  
  - `GET /api/results/{id}` — retrieve last score + feedback.  
  - `GET /api/health` — public health probe.
- **Policies:** 100 req/hour/user; JSON error schema; idempotency key accepted.

### 3) Resume Parser
- **Tech:** pdfminer.six + Tesseract (for images/low‑quality scans).
- **Purpose:** Extract normalized text, email/phone, skills entities; page-wise timings P95 < 500ms.
- **Details:** Language detection (en → geo later); regex + heuristics; structured output to DB.

### 4) Matching & Scoring
- **Tech:** Hybrid: keyword heuristics + embedding similarity (vectorized with sentence-transformers, stored as arrays in Postgres initially; Redis/pgvector optional later).
- **Purpose:** Produce feature vector for AI prompt (coverage %, skill gaps, years experience, education fit).
- **Latency:** P95 < 250ms per call.

### 5) AI Orchestrator
- **Tech:** OpenAI GPT‑4o‑mini (default) and GPT‑4o (fallback for ambiguous/long resumes). Temperature=0.3, max_tokens=900.
- **Purpose:** Craft ATS-style feedback JSON + recruiter-friendly summary. Enforces structured output with schemas.
- **Routing:** If resume length > N chars or OCR confidence < 0.7 → use GPT‑4o; else mini.
- **Fallbacks:**
  1. If OpenAI 5xx → retry with exponential backoff (3 attempts).
  2. If still failing → cached “degraded score” path from heuristics only.

### 6) Database
- **Tech:** PostgreSQL 15 (managed by Railway). SSL required.
- **Tables:**
  - `users(id, email, created_at, last_login)`
  - `resumes(id, user_id, src_url, text, entities_json, created_at)`
  - `jobs(id, user_id, title, company, jd_text, created_at)`
  - `matches(id, user_id, resume_id, job_id, score, rubric_json, model_used, latency_ms, created_at)`
- **Indexes:** `resumes(user_id)`, `matches(user_id)`, `matches(created_at)`, GIN on `entities_json`.
- **Rationale:** Queryability for history & analytics; relational integrity.

### 7) Object Storage
- **Tech:** Cloudinary (or S3). Keep source PDFs/PNGs. 7‑day retention (can be toggled).
- **Reason:** Cheap CDN, direct upload URL, simple deletes.

### 8) Cache (Planned, Week 5‑6)
- **Tech:** Redis. Cache last score by (resume_hash, jd_hash) for 24h.
- **Goal:** Reduce OpenAI cost, lower P95 by ~600–900ms on repeats.

### 9) Monitoring & Errors
- **Tech:** Sentry + structured logs (JSON).
- **What we log:** latency, tokens, cost, endpoint, user_id (pseudonymized), error traces.

### 10) Authentication
- **Tech:** Clerk. Frontend obtains JWT; Backend verifies signature + claims (issuer, expiry).

---

## 🔄 Data Flow (Happy Path)
1. **Upload** resume → Frontend POST `/api/resumes` with JWT.  
2. Backend stores file (Cloudinary) and metadata → DB `resumes` row.  
3. **Score** → Frontend POST `/api/score` with `resume_id` + JD text.  
4. Backend parses if needed → Matching → AI Orchestrator.  
5. AI returns structured feedback JSON → stored in `matches`.  
6. Backend responds to Frontend with score + advice in < 4s (P95).

### Failure Paths
- OpenAI 5xx → retry; if exhausted → degraded heuristic-only score with banner “AI unavailable”.  
- Bad file type → 400 client error from Frontend validation.  
- Auth invalid/expired → 401 with redirect to login.  
- DB down → 503 and Sentry alert; offer client “save later” state.

---

## ⚡ Performance & Latency
| Component | Target (P95) | Notes |
|---|---|---|
| Frontend request | < 80ms | Vercel edge |
| Backend non‑AI | < 300ms | includes auth verify |
| Parser | < 500ms/page | first page most important |
| Matching | < 250ms | vector similarity + heuristics |
| OpenAI call | < 2000ms | 4o‑mini default |
| End‑to‑end | < 4000ms | upload → score response |

Optimizations next: caching (Redis), prompt slimming (truncate irrelevant sections), parallel parse + match precompute.

---

## 🔒 Security
- HTTPS everywhere; CORS restricted to our frontend domain.  
- JWT verified server-side; roles: candidate/recruiter/admin.  
- Inputs sanitized; size limits (PDF ≤ 10MB, pages ≤ 15).  
- DB SSL; principle of least privilege; secrets in environment variables.

Threats & mitigations: unauthorized access (JWT), prompt injection (sanitization + schema validation), DoS (rate limits), API key theft (keys only server-side).

---

## 💰 Cost (Month, est. during course)
- OpenAI: ~$10 (≈1k scores via 4o‑mini).  
- Vercel/Railway/Cloudinary/Clerk: $0 within free tiers.  
- Total ≈ **$10/month**.

---

## 🧭 Changes Since Week 2 → Week 4
| Area | Week 2 | Week 4 | Why |
|---|---|---|---|
| Backend | Flask | **FastAPI** | async, type hints, OpenAPI |
| DB | MongoDB | **PostgreSQL** | relational analytics on matches |
| AI | GPT‑4 only | **Hybrid 4o‑mini/4o** | cost ↓, similar quality |
| Storage | Local | **Cloudinary/S3** | reliable uploads/CDN |
| Caching | none | **Redis (planned)** | P95 ↓ and cost ↓ |
| Auth | custom | **Clerk** | security & OAuth speed |

---

## 🗺️ Roadmap (Infra)
- **Week 5‑6:** Add Redis cache, auto retries, unit tests for parsers.  
- **Week 8‑10:** Backups, better error normalization, health checks.  
- **Week 12‑14:** Perf tuning, OWASP pass, dashboards (Grafana/Analytics).

---

## 🔗 Versions (Quick list)
- Frontend: React 18.2, Vite 5, Node 18  
- Backend: FastAPI 0.104, Python 3.11  
- DB: PostgreSQL 15  
- Auth: Clerk  
- AI: OpenAI GPT‑4o‑mini + GPT‑4o  
- Storage: Cloudinary/S3  
- Cache: Redis (planned)  

