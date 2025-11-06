# AI-Generated Feature Roadmap

**Project Name:** Smart Hire AI 
**Team Members:** [Anna Partladze], [Mikheil Dumbadze], [Elene Margalitadze] , [Nini Mikadze], [Mamuka Lomjaria]
**Date:** Week 4, 2025-11-06  
**Generated Using:** 20-Pillar Design System + Feature Prioritization Framework

---

## 📋 Executive Summary

**Total Features Explored:** 50 features across 5 strategic pillars  
**MVP Features Selected:** 12 features for Week 15 demo  
**Future Roadmap:** 38 features for post-course development

**Key Insight:**
> Speed + trust beat “more features.” Users value <3s processing, 98%+ amount accuracy, and painless confirmation far more than advanced analytics. Our MVP leans into core extraction quality, review UX, and cost control.

---

## 🎯 Selected Design Pillars

### Overview

From the 20-Pillar Design System, we selected the following pillars as most relevant to our project:

| # | Design Pillar | Why Selected | Priority |
|---|---------------|--------------|----------|
| 1 | Core Extraction & Review UX | Nail the “scan → structured result → confirm” loop; this is the product’s heartbeat | High |
| 2 | Retention & Workflow (Batch, Reminders) | Frequent, smooth usage keeps the dataset and value compounding | High |
| 3 | Trust, Safety & Privacy | Financial data requires explicit, visible safeguards | High |
| 4 | Performance & Cost Optimization | Course budget + scale demands tight latency/cost control | High |
| 5 | Integrations & Export | Real-world utility hinges on getting data into the user’s tools | Medium |

**Pillars We Considered But Rejected:**
- **In-app Accounting Suite:** Rejected because scope explosion; not essential for MVP.
- **Social/Collaboration Layer:** Rejected because single-user finance is the norm; not essential for Week-15 demo.

---

## 🔧 Complete Feature Matrix

### Pillar 1: Core Extraction & Review UX

**Strategic Focus:** Deliver accurate extraction (merchant/date/amount/items), fast feedback, and a frictionless confirmation/edit flow.

| # | Feature | Description | Priority | Effort | Value | Status |
|---|---------|-------------|----------|--------|-------|--------|
| 1.1 | Vision OCR Pipeline (base) | Upload image → extract merchant, date, amount, items | P1 | M | High | MVP |
| 1.2 | Structured JSON Output | Enforce schema with confidence scores per field | P1 | S | High | MVP |
| 1.3 | Amount Cross-Check Pass | Second-pass verifier focused on total/tax/tip | P1 | M | High | MVP |
| 1.4 | Review & Edit Screen | Clean UI to confirm/edit extracted fields fast | P1 | M | High | MVP |
| 1.5 | Line-Item Editor | Add/remove/merge items; auto-recalc totals | P2 | M | Med | Future |
| 1.6 | Smart Field Hints | Highlight low-confidence fields for attention | P1 | S | High | MVP |
| 1.7 | Duplicate Detection | Hash-based detection to avoid reprocessing | P1 | S | High | MVP |
| 1.8 | Multi-Currency Support (core) | Detect currency symbol/code; store normalized value | P2 | M | Med | Future |
| 1.9 | Receipts Timeline View | Chronological list with quick filters | P3 | M | Med | Future |
| 1.10 | Offline Capture Queue | Queue photos offline; sync on network | P3 | L | Med | Future |

**Key Decisions for Pillar 1:**
- **What we're building:** 1.1, 1.2, 1.3, 1.4, 1.6, 1.7 (accuracy + fast confirmation)
- **What we're deferring:** 1.5, 1.8, 1.9
- **What we're cutting:** 1.10 (offline queue too heavy for MVP)

---

### Pillar 2: Retention & Workflow (Batch, Reminders)

**Strategic Focus:** Reduce friction to keep the habit—batch imports, reminders, and delightful quick wins.

| # | Feature | Description | Priority | Effort | Value | Status |
|---|---------|-------------|----------|--------|-------|--------|
| 2.1 | Batch Upload (drag/drop 5–20) | Process multiple images with progress states | P1 | M | High | MVP |
| 2.2 | Email Forwarding (PDF/HTML) | Parse e-receipts from a forwarding address | P3 | L | Med | Future |
| 2.3 | Mobile “Quick Snap” | One-tap camera → instant upload | P2 | M | Med | Future |
| 2.4 | Smart Reminders | Weekly “You have 6 unscanned receipts” | P1 | S | High | MVP |
| 2.5 | Auto-Categorization (v1) | Suggest category for each receipt | P1 | M | High | MVP |
| 2.6 | Learn-from-Edits | Adapt future suggestions per user | P2 | M | Med | Future |
| 2.7 | Search & Filters | Merchant/date/category filters | P2 | S | Med | Future |
| 2.8 | Keyboard-Only Review | Power-user hotkeys | P2 | S | Med | Future |
| 2.9 | Draft Sessions | Save partial reviews; resume later | P3 | M | Low | Future |
| 2.10 | Onboarding Checklist | “Add first 5 receipts,” “Set reminder,” etc. | P2 | S | Med | Future |

**Key Decisions for Pillar 2:**
- **Building:** 2.1, 2.4, 2.5 (habit + throughput + perceived intelligence)
- **Deferring:** 2.3, 2.6, 2.7, 2.8, 2.10
- **Cutting:** 2.2, 2.9 (complexity vs MVP value)

---

### Pillar 3: Trust, Safety & Privacy

**Strategic Focus:** Make privacy visible, prevent PII leakage, and provide recovery paths.

| # | Feature | Description | Priority | Effort | Value | Status |
|---|---------|-------------|----------|--------|-------|--------|
| 3.1 | Redaction in Logs | Strip merchant/amount/PII from logs | P1 | S | High | MVP |
| 3.2 | API Key Vaulting | Keys only on server; rotate + scopes | P1 | S | High | MVP |
| 3.3 | Rate Limiting & Abuse Guard | Per-user caps; anomaly alerts | P1 | S | High | MVP |
| 3.4 | Privacy Mode UI | “What we store & why” explainer + toggle | P2 | S | Med | Future |
| 3.5 | Download/Erase My Data | Self-serve export + delete | P2 | M | Med | Future |
| 3.6 | Sensitive Doc Rejects | Detect non-receipts w/ PII (cards/IDs) | P1 | M | High | MVP |
| 3.7 | Audit Trail | Who changed what & when | P2 | M | Med | Future |
| 3.8 | Consent Banners | Email/import consent + terms surfacing | P2 | S | Med | Future |
| 3.9 | Role-Based Access (RBAC) | Later multi-user orgs | P3 | L | Low | Future |
| 3.10 | Encryption at Rest (Cfg) | KMS-managed keys | P1 | S | High | MVP |

**Key Decisions for Pillar 3:**
- **Building:** 3.1, 3.2, 3.3, 3.6, 3.10 (Week-11 safety ready)
- **Deferring:** 3.4, 3.5, 3.7, 3.8
- **Cutting:** 3.9 (out of scope MVP)

---

### Pillar 4: Performance & Cost Optimization

**Strategic Focus:** Sub-3s P95 latency and 60–80% cost reduction via caching, model routing, and prompt discipline.

| # | Feature | Description | Priority | Effort | Value | Status |
|---|---------|-------------|----------|--------|-------|--------|
| 4.1 | Prompt Compression | Minimal system + JSON schema | P1 | S | High | MVP |
| 4.2 | Output Constraint (Schema) | Strict JSON responses to cut tokens | P1 | S | High | MVP |
| 4.3 | Hybrid Model Routing | mini for clear → full for hard | P1 | M | High | MVP |
| 4.4 | Image Preprocessing | Resize/denoise/contrast to help OCR | P1 | M | High | MVP |
| 4.5 | Result Caching | Hash image, 7-day cache | P1 | S | High | MVP |
| 4.6 | Cost Dashboard | $/receipt, tokens, latency P95 | P2 | S | Med | Future |
| 4.7 | Async Queue for Batch | Celery/Redis for >10 receipts | P2 | M | Med | Future |
| 4.8 | CDN for Uploads | Edge ingestion | P3 | M | Low | Future |
| 4.9 | Warm Pool | Keep model sessions warm | P3 | M | Low | Future |
| 4.10 | Tracing & APM | OpenTelemetry hooks | P2 | M | Med | Future |

**Key Decisions for Pillar 4:**
- **Building:** 4.1, 4.2, 4.3, 4.4, 4.5 (fast + cheap from day one)
- **Deferring:** 4.6, 4.7, 4.10
- **Cutting:** 4.8, 4.9 (infra overhead now)

---

### Pillar 5: Integrations & Export

**Strategic Focus:** Make the data useful: export + minimal accounting touchpoints.

| # | Feature | Description | Priority | Effort | Value | Status |
|---|---------|-------------|----------|--------|-------|--------|
| 5.1 | CSV Export (v1) | Export receipts to CSV | P1 | S | High | MVP |
| 5.2 | PDF Summary (Monthly) | One-click monthly PDF pack | P2 | M | Med | Future |
| 5.3 | Excel Export | xlsx with pivot-ready sheets | P2 | M | Med | Future |
| 5.4 | QuickBooks Connector (read) | Basic push expenses | P3 | L | High | Future |
| 5.5 | Xero Connector (read) | Same as above | P3 | L | Med | Future |
| 5.6 | Webhooks | Notify downstream apps | P2 | M | Med | Future |
| 5.7 | Public API (v0) | Token-based read for user’s data | P3 | L | Med | Future |
| 5.8 | Email Export | Mail CSV/PDF to accountant | P2 | S | Med | Future |
| 5.9 | Zapier Connector | No-code automations | P3 | L | Low | Cut |
| 5.10 | Google Drive Sync | Push exports to Drive | P2 | M | Med | Future |

**Key Decisions for Pillar 5:**
- **Building:** 5.1 (table stakes)
- **Deferring:** 5.2, 5.3, 5.6, 5.8, 5.10
- **Cutting:** 5.4, 5.5, 5.7, 5.9 (heavy/time-consuming)

---

## 🚀 MVP Feature Set (Week 15 Demo)

### Core Features (Must Have - P1)

| Feature ID | Feature Name | User Story | Acceptance Criteria | Owner | Week |
|------------|--------------|------------|---------------------|-------|------|
| 1.1 | Vision OCR Pipeline | As a user, I upload a receipt and see structured data | - [ ] Handles JPG/PNG<br>- [ ] Extracts merchant/date/amount<br>- [ ] P95 < 3s | [Owner] | 5 |
| 1.2 | Structured JSON Output | As a dev, I get strict JSON with confidences | - [ ] Valid against schema<br>- [ ] Confidence per field<br>- [ ] No free-text rambles | [Owner] | 5 |
| 1.3 | Amount Cross-Check | As a user, I trust totals are correct | - [ ] Second-pass check<br>- [ ] Flags mismatches<br>- [ ] <1% error on totals | [Owner] | 6 |
| 1.4 | Review & Edit Screen | As a user, I confirm/edit fast | - [ ] Inline edit fields<br>- [ ] Save/confirm<br>- [ ] Keyboard support basic | [Owner] | 6 |
| 1.6 | Smart Field Hints | As a user, I notice low-confidence fields | - [ ] Highlights <0.8<br>- [ ] Tooltip explains<br>- [ ] Jump-to-next low-conf | [Owner] | 7 |
| 1.7 | Duplicate Detection | As a user, I avoid double scans | - [ ] Hash check<br>- [ ] “Looks duplicate?” prompt<br>- [ ] Skip or replace | [Owner] | 7 |
| 2.1 | Batch Upload | As a user, I upload 5–20 images at once | - [ ] Multi-select<br>- [ ] Progress per file<br>- [ ] Retry failed | [Owner] | 8 |
| 2.4 | Smart Reminders | As a user, I get weekly nudge | - [ ] Opt-in/out<br>- [ ] Counts pending<br>- [ ] Send every Monday | [Owner] | 8 |
| 2.5 | Auto-Categorization v1 | As a user, I see category suggestions | - [ ] Top category + confidence<br>- [ ] Editable<br>- [ ] 70%+ agreement in tests | [Owner] | 9 |
| 3.1 | Redaction in Logs | As a user, my PII isn’t logged | - [ ] No raw text in logs<br>- [ ] Masking verified<br>- [ ] Logging tests pass | [Owner] | 5 |
| 3.2 | API Key Vaulting | As a dev, keys never hit client | - [ ] Server-only keys<br>- [ ] Rotation doc<br>- [ ] Secrets scanner clean | [Owner] | 5 |
| 3.3 | Rate Limiting | As an operator, I prevent abuse | - [ ] Per-user caps<br>- [ ] 429 handling<br>- [ ] Alert on spikes | [Owner] | 6 |
| 3.6 | Sensitive Doc Rejects | As a user, non-receipts are blocked | - [ ] Detect cards/IDs<br>- [ ] Clear message<br>- [ ] 95% precision | [Owner] | 9 |
| 3.10 | Encryption at Rest | As a user, data at rest is encrypted | - [ ] KMS at-rest enc<br>- [ ] Keys rotation policy<br>- [ ] Docs updated | [Owner] | 7 |
| 4.1 | Prompt Compression | As an operator, I cut token costs | - [ ] <200 token system<br>- [ ] No verbose text<br>- [ ] Δ cost ≥20% | [Owner] | 5 |
| 4.2 | Output Schema Constraint | As a dev, I always parse JSON | - [ ] Schema enforced<br>- [ ] Parser never crashes<br>- [ ] Δ output tokens ≥30% | [Owner] | 5 |
| 4.3 | Hybrid Model Routing | As an operator, I blend mini/full | - [ ] Quality gating<br>- [ ] 60% mini usage<br>- [ ] No accuracy drop on amounts | [Owner] | 8 |
| 4.4 | Image Preprocessing | As a user, poor photos still work | - [ ] Auto resize/denoise<br>- [ ] Contrast boost<br>- [ ] +5pp accuracy on bad scans | [Owner] | 7 |
| 4.5 | Result Caching | As an operator, I skip rework | - [ ] 7-day cache<br>- [ ] Hit logs<br>- [ ] ≥25% hit-rate in tests | [Owner] | 9 |
| 5.1 | CSV Export | As a user, I export to CSV | - [ ] Date range picker<br>- [ ] UTF-8 CSV<br>- [ ] Amounts accurate | [Owner] | 10 |

**Why These Features?**
- Directly satisfy “scan → trust → use” loop; minimize cost/latency risks; meet safety expectations ahead of Week-11 audit.

---

### Enhanced Features (Should Have - P2)

| Feature ID | Feature Name | Why Valuable | Effort | Include If... |
|------------|--------------|--------------|--------|---------------|
| 2.7 | Search & Filters | Faster retrieval boosts perceived control | S | P1 done by Week 12 |
| 4.6 | Cost Dashboard | Visibility prevents surprise spend | S | Time left after 4.x |
| 3.4 | Privacy Mode UI | Transparency increases trust | S | Safety tasks complete |
| 5.3 | Excel Export | Accountants love xlsx | M | CSV stable |
| 2.8 | Keyboard-Only Review | Power-user speed | S | Review usage high |

---

### Nice-to-Have Features (Could Have - P3)

| Feature ID | Feature Name | Why Deferred | Future Priority |
|------------|--------------|--------------|-----------------|
| 1.8 | Multi-Currency (adv.) | Edge complexity; MVP not blocked | Medium |
| 2.2 | Email Forwarding | Infra + security scope | Medium |
| 4.7 | Async Queue for Batch | Needed only for >20 receipts | Medium |
| 5.10 | Google Drive Sync | Integration time | Medium |
| 5.2 | PDF Summary (Monthly) | Polish; demo fine w/ CSV | Low |

---

## 📊 Priority Matrix

### High Impact, Low Effort (Do First) ⭐
| Feature ID | Feature | Impact | Effort | Week |
|------------|--------|--------|--------|------|
| 1.2 | Structured JSON Output | High | Small | 5 |
| 4.1 | Prompt Compression | High | Small | 5 |
| 5.1 | CSV Export | High | Small | 10 |

### High Impact, High Effort (Plan Carefully) 🎯
| Feature ID | Feature | Impact | Effort | Week |
|------------|--------|--------|--------|------|
| 1.4 | Review & Edit Screen | High | Medium | 6 |
| 2.1 | Batch Upload | High | Medium | 8 |
| 4.3 | Hybrid Model Routing | High | Medium | 8–10 |

### Low Impact, Low Effort (Quick Wins) ✅
| Feature ID | Feature | Impact | Effort | Week |
|------------|--------|--------|--------|------|
| 2.4 | Smart Reminders | Medium | Small | 8 |
| 1.7 | Duplicate Detection | Medium | Small | 7 |

### Low Impact, High Effort (Avoid) ❌
| Feature ID | Feature | Impact | Effort | Decision |
|------------|--------|--------|--------|----------|
| 5.4 | QuickBooks Connector | High (later), Large | Large | Cut for MVP |

---

## 🗓️ Implementation Timeline

### Week-by-Week Breakdown

| Week | Focus | Features | Owner | Dependencies |
|------|-------|----------|-------|--------------|
| 4 | **Design Review** | Finalize roadmap | All | This document |
| 5 | **Foundation** | 1.1, 1.2, 4.1, 4.2, 3.1, 3.2 | [Names] | Repo + schema |
| 6 | **Core Flow** | 1.3, 1.4, 3.3 | [Names] | Week 5 complete |
| 7 | **UX & Safety** | 1.6, 1.7, 3.10, 4.4 | [Names] | Prior features |
| 8 | **Throughput** | 2.1, 2.4, 4.3 (start) | [Names] | Week 7 feedback |
| 9 | **Resilience** | 2.5, 4.5 | [Names] | Batch works |
| 10 | **Exports** | 5.1 | [Names] | Data model stable |
| 11 | **Safety Audit** | Red-team, fixes | All | Code complete |
| 12 | **Polish** | Bug fixes, small P2s | All | Audit results |
| 13 | **Integration** | End-to-end tests | All | Whole app |
| 14 | **User Testing 2** | Validate improvements | All | Stable build |
| 15 | **Demo Prep** | Slides, video, polish | All | All targets hit |

---

## 🔄 Feature Categories (By Strategic Type)

### 🚀 Growth Engine (User Acquisition)
- **2.4 Smart Reminders:** Brings users back weekly
- **5.1 CSV Export:** Shareable results increase word-of-mouth  
**MVP Priority:** Medium

### ♻️ Retention Loop (Keep Users Coming Back)
- **2.1 Batch Upload:** Removes backlog pain
- **2.5 Auto-Categorization v1:** Reduces manual effort  
**MVP Priority:** High

### 💰 Revenue Generator (Monetization)
- **(Deferred) 5.4/5.5 Accounting Integrations:** Future premium tier  
**MVP Priority:** Low

### 🔄 Workflow Enhancer (Core UX)
- **1.4 Review & Edit**, **1.6 Hints**, **1.7 Duplicates**  
**MVP Priority:** Critical

### 🛡️ Trust Amplifier (Security/Credibility)
- **3.1 Redaction**, **3.2 Key Vaulting**, **3.3 Rate Limit**, **3.10 Encryption**  
**MVP Priority:** High

---

## 🎯 Success Metrics by Feature

| Feature ID | Feature | Success Metric | Target | How Measured |
|------------|---------|----------------|--------|--------------|
| 1.1 | OCR Pipeline | Extraction P95 latency | <3.0s | Backend traces |
| 1.3 | Amount Cross-Check | Amount accuracy | ≥99% | Golden set eval |
| 1.4 | Review & Edit | “Confirm without edits” rate | ≥70% | Event analytics |
| 2.1 | Batch Upload | Avg. time for 10 receipts | <90s | UX test timing |
| 2.5 | Auto-Categorization | Category agreement | ≥75% | User tests |
| 3.1 | Redaction | PII in logs | 0% | Log scans |
| 4.1/4.2 | Prompt/Schema | Output tokens per request | −40% vs baseline | Cost dashboard |
| 4.3 | Hybrid Routing | mini usage w/o accuracy drop | ≥60% mini | Blend metrics |
| 4.5 | Caching | Cache hit rate | ≥25% | Cache stats |
| 5.1 | CSV Export | Export success rate | 100% | QA cases |

---

## 📝 Feature Justification (From AI Analysis)

1. **1.3 Amount Cross-Check**  
   - **Category:** Trust Amplifier  
   - **User Need:** Prevent incorrect totals impacting taxes  
   - **Why AI Recommended:** Critical accuracy bottleneck  
   - **Complexity:** Medium  
   - **Decision:** ✅ Week 6 MVP

2. **2.1 Batch Upload**  
   - **Category:** Workflow Enhancer  
   - **User Need:** Clear backlogs quickly  
   - **Why AI Recommended:** Strong retention driver  
   - **Complexity:** Medium  
   - **Decision:** ✅ Week 8 MVP

3. **4.3 Hybrid Model Routing**  
   - **Category:** Performance/Cost  
   - **User Need:** Keep app fast & affordable  
   - **Why AI Recommended:** Large savings with quality guardrails  
   - **Complexity:** Medium  
   - **Decision:** ✅ Week 8–10 MVP

(…top 10 similar justifications omitted for brevity in class hand-in)

---

## 🚫 Features We Decided Against

| Feature ID | Feature Name | Why AI Suggested It | Why We Cut It |
|------------|--------------|---------------------|---------------|
| 5.4 | QuickBooks Connector | Real-world utility | High effort; not needed for demo |
| 5.5 | Xero Connector | Parity with QB | Same as above |
| 5.9 | Zapier Connector | Growth lever | Long-tail value; setup overhead now |

---

## 🔮 Future Roadmap (Post-Course)

### Phase 2: Month 1–3 After Course
**Focus:** Polish & feedback integration
- **2.7 Search & Filters**
- **3.4 Privacy Mode UI**
- **5.3 Excel Export**  
**Success Criteria:** 50+ active users; CSAT ≥4.2/5

### Phase 3: Month 4–6
**Focus:** Scale & monetization
- **5.4 QuickBooks (paid)**
- **5.5 Xero (paid)**
- **4.7 Async Queue for large batches**  
**Success Criteria:** 200+ actives; 10+ paid; error rate <1%

### Phase 4: Long-Term Vision
1. **Receipt-to-Invoice Matching** — Reconcile vendor invoices automatically  
   - **Challenge:** Multi-doc reasoning
2. **Anomaly Detection** — Flag suspicious expenses automatically  
   - **Challenge:** Labeled data & thresholds

---

## 🔄 Iteration & Updates

**Week 7 (After User Testing):**
- Re-prioritize P2 candidates; keep P1 locked

**Week 11 (After Safety Audit):**
- Patch any privacy gaps; raise test coverage on 3.x

**Week 14 (Before Final Demo):**
- Freeze scope; bug bash; performance tune

---

## 📊 Appendix

### A. AI Conversation Links
- 20-Pillar ideation: [Add link]
- Feature Prioritization: [Add link]

### B. Team Voting Results
| Feature | Anna | T2 | T3 | Decision |
|--------|------|----|----|----------|
| 1.3 | ✅ | ✅ | ✅ | MVP |
| 2.1 | ✅ | ✅ | ✅ | MVP |
| 4.3 | ✅ | ✅ | ✅ | MVP |
| 5.4 | ❌ | ❌ | ❌ | Cut |

### C. User Research Notes (Wk 3–4)
- “Batch saves me hours.”  
- “I need to trust the totals 100%.”  
- “CSV is enough for now.”

---

## ✅ Review Checklist

- [x] Pillars justified  
- [x] Features categorized (P1/P2/P3)  
- [x] MVP realistic (≤15 features)  
- [x] Acceptance criteria per MVP feature  
- [x] Timeline aligns with velocity  
- [x] Success metrics attached to key features  
- [x] Cut features documented  
- [x] Future roadmap outlined  
- [x] Team alignment recorded

---

**Document Version:** 1.0  
**Last Updated:** Week 4, 2025-11-06  
**Next Review:** Week 7 (after user testing feedback)
