# Prioritization (RICE)

**Reach** = users per quarter out of 1,000 target users | **Impact** = 0.25 / 0.5 / 1 / 2 / 3 | **Confidence** = % | **Effort** = person-months
**Score = (Reach x Impact x Confidence) / Effort**

These are **planning estimates (assumption A8), not measured data**. They were adjusted after competitor research and the rationale is in the last column. The point of the table is the reasoning and the ranking logic; re-score after validation.

| Feature | Reach | Impact | Conf. | Effort | Score | Rationale |
|---|---|---|---|---|---|---|
| Severity flagging | 1000 | 3 | 90% | 1.5 | **1800** | Core to the problem; uses the report's own ranges, so low risk |
| Plain-language explanations | 1000 | 3 | 90% | 2 | **1350** | Table stakes now, so needed but not a differentiator |
| Follow-up reminders | 800 | 2 | 60% | 1 | **960** | Our main differentiator; cheap to build; confidence is lower because the behaviour change is unproven |
| Upload + extraction (any lab) | 1000 | 3 | 70% | 3.5 | **600** | Prerequisite for everything; confidence and effort reflect multi-format difficulty |
| Next-step guidance | 800 | 2 | 70% | 2 | **560** | Needed to link understanding to action; needs medical review |
| Hindi / regional language | 600 | 2 | 80% | 2.5 | **384** | High reach in India but adds content review cost |
| Family profiles | 500 | 2 | 70% | 2 | **350** | Raised after desk research and competitor review: caregivers are the target segment |
| Trend tracking | 500 | 2 | 70% | 3 | **233** | Competitors already offer it; needs multi-report data first |
| Doctor booking | 400 | 2 | 50% | 4 | **100** | Incumbents bundle consults; we'd compete on their strength |

## Decisions
- **MVP:** flagging, explanations, extraction, next steps, reminders. Extraction scores lower but is a hard dependency, so it ships regardless of score.
- **v1.1:** Hindi, family profiles
- **v1.2:** trends
- **Not planned:** doctor booking

## Sensitivity checks
- If extraction accuracy is poor, effort for the upload feature rises and confidence falls. Fallback: manual entry of key values for the MVP.
- If the survey shows few people have multi-lab reports (H1), family profiles and extraction priority drop and the positioning needs rethinking.
- If reminders do not move follow-up in the pilot, the differentiation weakens. That is the riskiest assumption, so test it first.
