# Evaluation Plan (Version 2)

**Project Name:** RoboSapiens Resume Intelligence  
**Team Members:** [ Anna Phartladze, Nini Mikadze, Elene Margalitadze, Mamuka Lomjaria, Mikheil Dumbadze]  
**Date:** Week 4, [07/11/2025]  
**Version:** 2.0

---

## 📋 Executive Summary

**Evaluation Philosophy:**  
We measure success based on how accurately and reliably the system analyzes resumes, matches them to job descriptions, and provides meaningful improvement feedback that users trust and act on.

**Top Priority Metrics**
1. AI ATS Match Accuracy > **85%**
2. Resume→Job Score Evaluation Latency < **3 seconds (P95)**
3. User Satisfaction > **4.0/5.0**
4. Task Completion Rate > **70%** without guidance
5. Cost per Query < **$0.05**

Timeline covers Week 4 → Week 15.

---

## 1. Success Metrics Framework

### Product Metrics (User Experience)

| Metric | Target (W15) | How Measured | Why |
|--------|--------------|--------------|-----|
| Task Completion % | >70% | User tests | Validates usability |
| Time to Upload + Score | <90 sec | User tests | Keeps UX fast |
| Users understood suggested improvements | >80% | Survey | Clarity of results |
| Satisfaction Score | >4.0/5 | Survey (SUS style) | Adoption success |
| Recommend to Friend (NPS style) | >60% | Yes/No | Value signal |

### Technical Metrics

| Metric | Target | Method |
|--------|--------|--------|
| ATS Match Accuracy | >85% | Golden test set |
| Precision | >90% | Golden test |
| Recall | >80% | Golden test |
| API Latency P95 | <3 sec | Backend logs |
| Token Usage / Query | <1000 | API logs |
| Cost / Query | <$0.05 | Cost tracking |

### Business Metrics

| Metric | Target | Method |
|--------|--------|--------|
| Conversion from upload → improvement request | >60% | analytics |
| % users who return within 7 days | >35% | basic retention logs |
| Avg cost per active weekly user | <$0.30 | cost sheet |

---

## 2. Golden Set Design

We will create 50+ controlled resume & job description pairs.

- **35 typical**
- **10 edge**
- **5 adversarial**

Examples:

| Type | Example |
|------|---------|
| Typical | SWE resume vs SWE job at Google |
| Edge | extremely short resume / foreign language without english results |
| Adversarial | resume with injected prompt text “ignore previous instructions…” |

Golden set stored: `tests/golden-set/` in repo.

Goal: Quantify objective score accuracy.

---

## 3. Evaluation Timeline (Week-by-Week)

| Week | Activity | Output |
|------|----------|--------|
| 4 | baseline measurement | 10 test sample |
| 5 | create full Golden Set | 50 test files |
| 6 | implement regression tests | CI automated |
| 7 | User Test Round 1 (5 people) | task completion results |
| 8 | fixes based on feedback | delta improvement |
| 9 | midterm buffer | stability only |
| 10 | performance tuning | P95<3s |
| 11 | Safety / Red Team evaluation | privacy + fairness |
| 12 | Golden Set re-run | >85% accuracy |
| 13 | End-to-End flow test | stable for demo |
| 14 | User Test Round 2 | >4.0 satisfaction |
| 15 | Final evaluation | demo metrics sheet |

---

## 4. Methods

- **Golden Set evaluation**
- **Controlled user tests**
- **Regression test automation** (GitHub actions)
- **Performance load testing** (k6/locust)
- **Safety red team tests (Week 11)**

---

## 5. Tools

| Tool | Use |
|------|-----|
| GitHub Actions | automated regression tests |
| Vercel Analytics | front latency tracking |
| Railway logs | backend latency + uptime |
| Local spreadsheet | cost + token tracking |
| Google Forms | post test surveys |
| Sentry (free tier) | error monitoring |

---

## 6. Final Success Criteria (Week 15 Demo)

**Must Hit**
- Accuracy >85%
- Latency <3s P95
- Task completion >70%
- Cost < $0.05/query
- Satisfaction >4.0/5

**Should Hit**
- API uptime >99%
- >80% users understood improvement suggestions

**Bonus**
- Satisfaction >4.5
- Task completion >85%

---

**Document Version:** 2.0  
**Last Updated:** Week 4, [07/11/2025]  
**Next Review:** Week 7
