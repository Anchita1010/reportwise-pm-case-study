# Assumptions register

Everything in this project that is **not** backed by a cited source is listed here. Confidence is my own judgement, not data.

| ID | Assumption | Basis | Confidence | How to validate | If wrong |
|---|---|---|---|---|---|
| A1 | Many people in India hold reports from more than one lab or hospital | Common experience (home collection, hospital visits, employer checkups); no data | Medium | Survey Q13 | Drop lab-agnostic positioning; consider a lab-partner model |
| A2 | Caregivers managing family reports are the most underserved segment | Reasoned from persona; no data | Medium | Survey Q12 plus 3+ caregiver interviews | Aim at first-time testers instead |
| A3 | Lab-owned smart reports mostly work only on that lab's own reports | Public pages suggest it, not tested | Low-Medium | Try each product with an outside report | Differentiation collapses to follow-up loop only |
| A4 | Patient-facing reminders raise follow-up | Indirect support from clinician-side health IT studies | Low | Reminders vs no-reminders pilot | Reposition around neutrality and family view |
| A5 | Users will upload sensitive reports to a non-lab product | None | Low | Prototype tests, landing-page smoke test | Need a trusted distribution partner |
| A6 | Extraction from varied report formats can reach usable accuracy | Typical for document AI, not tested on Indian lab formats | Medium | Test on 20 sample reports | Fall back to manual entry of key values |
| A7 | Hindi explanations materially increase reach | Language diversity in India | Medium | Survey Q18 | Delay Hindi |
| A8 | RICE reach and impact scores in `04-prioritization.md` | My planning estimates | Low | Revisit after validation | Re-rank roadmap |

## Riskiest first
A5 and A4 decide whether the product works. A1 and A3 decide whether the positioning is right. Test those four before building anything.
