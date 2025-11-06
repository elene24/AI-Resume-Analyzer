# RAG Strategy

**Team Name:** RoboSapiens  
**Project:** AI Resume Analyzer (“RoboSapiens Resume Intelligence”)  
**Date:** 2025-11-07

---

## 1. Do We Need RAG?

**Decision:** ☑ YES, we're using RAG  |  ☐ NO, we're not using RAG

**Reasoning:**  
Our app must compare candidate resumes against job descriptions and a small competency glossary, then justify scores with quotes. Traditional retrieval over our *own* corpus (resumes, JDs, competency snippets) is the simplest, cheapest, and fastest path to accuracy and explainability. We already run PostgreSQL; adding **pgvector** keeps ops simple and cost near‑zero for MVP.

---

## 2. Knowledge Sources

### Primary Knowledge Sources

**Source 1: `resumes` table (parsed text + metadata + embeddings)**  
- **Type:** Structured DB records (normalized text extracted from uploaded PDF/DOCX)  
- **Location:** PostgreSQL → schema `public.resumes` (Railway)  
- **Quantity (W5):** ~50–200 records (avg 1–3 pages each)  
- **Projected (W10–15):** 1,000–2,000 records  
- **Update Frequency:** Ad-hoc (whenever users upload)  
- **Content Description:** Full resume text split by sections (summary, experience, skills, education), file URL, owner user_id, embedding vector (1536‑dim).  

**Source 2: `job_descriptions` table**  
- **Type:** Structured DB records (text blobs)  
- **Location:** PostgreSQL → schema `public.jobs`  
- **Quantity (W5):** ~20–50 JDs; grows with tests  
- **Update Frequency:** Ad-hoc (per analysis session)  
- **Content Description:** Raw JD text, normalized requirements, embedding vector (1536‑dim).  

**Source 3: `competencies` reference library**  
- **Type:** Curated text snippets (short definitions/examples)  
- **Location:** PostgreSQL → schema `public.competencies` (seeded)  
- **Quantity:** 100–300 short snippets (~1–3 sentences)  
- **Update Frequency:** Weekly during course  
- **Content Description:** Canonical skill/role competency phrases to improve recall & explainability (e.g., “Designed/owned OKRs”, “Production on-call”, “ETL/ELT”).

---

## 3. RAG Architecture Choice

### ☑ Option A: Traditional RAG (Vector Search with pgvector)
```
User Query (JD + analysis mode) → Embed Query → Vector Search (pgvector) → Top‑K chunks →
Augment Prompt (with source anchors) → LLM → Scored Response + Citations
```
**Our reasoning:**  
- Our corpus is text documents we control.  
- Content changes are moderate (uploads), not high‑frequency streaming.  
- pgvector keeps latency and cost low while staying in our existing DB.  
- We need **citations** to justify fit scores to recruiters.

(We may add a **hybrid** DB+vector flow later for structured filters like years‑of‑experience.)

---

## 4. Technical Implementation

### Embedding Model
- **Model Name:** `text-embedding-3-small` (OpenAI)  
- **Dimensions:** 1536  
- **Cost:** ~$0.02 per 1M tokens (input)  
- **Why:** Best price/quality for short‑to‑medium text chunks; sufficient for resume/JD similarity.

### Vector Database
- **Service/Tool:** PostgreSQL 15 + **pgvector** (Railway)  
- **Index:** `ivfflat` over 1536‑dim vectors (lists = 100 * sqrt(N_chunks), tuned later)  
- **Similarity Metric:** Cosine distance (`vector <#>`)  
- **Why:** Single datastore (simplicity), free tier friendly, SQL joins with metadata filters.

### Chunking Strategy
- **Method:** Section-aware + recursive splitter fallback  
- **Chunk Size:** ~500 tokens target (350–650 adaptive)  
- **Overlap:** 100 tokens (to preserve boundary context)  
- **Notes:** Prefer semantic section boundaries (Experience entries, Skills bullets, Education). Fallback to recursive character splitter if section parse fails.

### Retrieval Parameters
- **Top K:** 5 (MVP), tunable to 7–8 if recall suffers  
- **Similarity Threshold:** 0.72 cosine‑sim (drop if below)  
- **Reranking:** **No** for MVP; optional Week 10 with a cross‑encoder (e.g., `mixedbread-ai/mxbai-rerank-base-v1`) if precision at K needs lift  
- **Max Context to LLM:** ≤ 2,000 tokens (keep P95 latency < 3s)

### Prompt & Grounding
- Inject retrieved chunks with **source anchors** (table, id, section, character span).  
- System instruction: “Cite only from provided context; if missing, say ‘insufficient evidence’.”  
- Output schema: `{score: 0–100, strengths[], gaps[], citations[]}`.

---

## 5. Citation Strategy

**Format (inline footnotes):**
```
Strength: Led on-call rotations for a production service [resume:123#exp[2]].
Gap: No evidence of Apache Airflow usage [jd:45#req[data-pipelines]].
```

**Displayed to users:**  
- **Inline footnotes** in the summary cards.  
- **Expandable “Sources”** panel with file link (Cloudinary), section name, and snippet preview.  
- **Confidence score** per citation (retrieval similarity 0–1 rounded to 2 decimals).

**Implementation:**  
- Inline: Yes  
- Footnotes panel: Yes  
- Source links: Yes (resume file URL; JD view)  
- Confidence: Yes (similarity as `confidence` field on each citation)

---

## 6. RAG Evaluation Plan

**Success Metrics**  
- **Relevance@K:** ≥ 80% of queries have answer within Top‑5 chunks  
- **Latency (Retrieval):** ≤ 150 ms P95 (DB only)  
- **End‑to‑end Latency:** ≤ 3 s P95 (with LLM)  
- **Cost/query:** ≤ $0.005 for retrieval+embedding amortized (excl. generation)  
- **User Helpfulness:** ≥ 4/5 rating in Round‑1 tests

**Golden Queries (examples)**  
1. “Evidence of leading on‑call rotations?” → Resume experience bullets; competency “on‑call”  
2. “Hands-on with Airflow/ETL?” → Resume skills/experience; JD ‘data pipelines’ req  
3. “Quantified impact (KPIs/OKRs)?” → Resume achievements with numbers  
4. “Cloud provider depth (AWS vs GCP)?” → Skills/experience; competency snippets  
5. “Team leadership vs IC work?” → Resume summary/experience phrases

---

## 7. Alternative (Not Using RAG) — *For reference only*
N/A for MVP. If disabled, we’d call only LLM with the entire resume/JD (expensive, lower explainability). RAG provides cheaper tokens and trustworthy citations.

---

## 8. Implementation Timeline

- **Week 6:** Enable pgvector, create tables/index; build chunker; backfill embeddings for 50 sample resumes/JDs.  
- **Week 7:** Wire retrieval in API; add citation anchors; golden set of 30 queries.  
- **Week 8:** Tune K and threshold; add caching of nearest‑neighbor ids; UX for citations.  
- **Week 9:** Regression tests; export eval dashboard; prep for User Testing Round‑1.  
- **Week 10:** (Optional) Add cross‑encoder re‑ranker if precision needs lift.

---

## 9. Risks and Mitigations

**Risk 1: Poor recall at K=5**  
- *Mitigation:* Increase K→8; enlarge chunks to 700 tokens; add competency prior to query.

**Risk 2: Latency spikes**  
- *Mitigation:* IVFFLAT tuning (lists, probes); cache frequent (JD, query) → top‑ids in Redis.

**Risk 3: Hallucinated claims**  
- *Mitigation:* Strict system prompt (“only from context”); require citation per strength/gap; mark items with no citation as “insufficient evidence”.

**Risk 4: Cost growth**  
- *Mitigation:* Pre‑embed only once; reuse embeddings; cap total context tokens; prefer GPT‑4o‑mini unless low confidence.

---

## 10. Resources and References

- **pgvector**: https://github.com/pgvector/pgvector  
- **OpenAI embeddings**: https://platform.openai.com/docs/guides/embeddings  
- **Chunking**: Recursive character/section splitter (custom)  
- **Evaluation**: Internal golden set scripts; metrics logged to Postgres

**Owners**  
- RAG setup: Elene Margalitadze  
- Document processing: Mikheil Dumbadze  
- Evaluation: Anna Partladze

---

## Appendix: RAG Architecture Diagram

```mermaid
graph LR
    U[User (Recruiter)] --> F[Frontend (Vercel)]
    F --> A[/API: /analyze/]
    A -->|embed query| E[OpenAI text-embedding-3-small]
    A -->|pgvector cosine| V[(PostgreSQL + pgvector)]
    V --> K[Top‑K Chunks + anchors]
    K --> P[Prompt Augmenter]
    P --> L[LLM (GPT‑4o‑mini/4o)]
    L --> R[Response JSON {score, strengths, gaps, citations}]
    R --> F
```

