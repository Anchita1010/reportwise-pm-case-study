# ReportWise: a lab-agnostic report companion for Indian families

> **One-line pitch:** Upload a diagnostic report from *any* lab or hospital, understand it in plain language, and actually follow through on what it says.

**Role:** Product Manager (solo case study) | **Domain:** HealthTech, India | **Scope:** research, competitor analysis, PRD, prioritization, metrics, wireframes, roadmap

> **Note on method.** This is a hypothetical, solo case study. I did **not** run primary user research. Problem evidence comes from published studies, competitor findings come from public product pages, and everything else is a labelled assumption ([`assumptions.md`](01-research/assumptions.md)). The survey and interview kit is built and is the first step of the roadmap.

![ReportWise core flow](design/flow.png)

---

## 1. The problem
Diagnostic reports reach people as PDFs or WhatsApp images full of values, units and reference ranges. Many patients cannot tell what is serious, what is borderline and what is normal, and many never follow up on abnormal results.

**Who feels it:** first-time testers, people managing a chronic condition, and caregivers handling reports for parents in different cities.

## 2. What already exists (and why that changes the question)
Competitor research showed this is **not** an empty space. Tata 1mg, Redcliffe Labs, Healthians, Dr Lal PathLabs and PharmEasy (Swasth.AI) already offer smart reports, AI explanations or expert consults. Software vendors are also selling white-label smart reports to labs, so "explaining a report" is becoming table stakes.

So the real question is not *"can we explain a report?"* but:

> **Who helps the person whose reports come from many labs, and who makes sure the follow-up actually happens?**

Details and sources: [`02-competitor-analysis.md`](02-competitor-analysis.md)

## 3. Evidence for the problem
Published research supports both halves of the problem: people struggle to interpret lab results, and abnormal results are often not acted on. Full list with caveats: [`01-research/desk-research.md`](01-research/desk-research.md)

| What the evidence says | Source | Caveat |
|---|---|---|
| Among 1,817 adults, 77% with higher numeracy and literacy spotted an out-of-range result, but only 38% with lower skills did | Zikmund-Fisher et al., *J Med Internet Res*, 2014 | US study, test-result display experiment |
| Patients face significant challenges understanding lab results (survey of 203, interviews with 13) | *JMIR* mixed-methods study, PMC7752528 | US patient-portal users |
| 85% of 1,619 sampled posts on a lab-results Q&A site were people trying to understand their results (an earlier study cited in the review) | Review in *J Appl Lab Med* | Online Q&A, self-selected |
| In one Indian hospital study (110 patients), about 35% (38 of 110) said they did not understand their test results | Raja et al., *Int J Community Med Public Health*, 2019 | Small sample, single hospital near Chennai, many low-literacy patients |
| Missed follow-up of abnormal lab results in ambulatory care ranged from 6.8% to 62% across studies | Callen et al., *J Gen Intern Med*, 2012 | Measures *clinician* follow-up, mostly Western settings |
| Health IT raised follow-up rates by about 15 percentage points in controlled studies | Georgiou et al., systematic review, 2019 | Clinician-facing tools, not patient reminders |

**What I could not find:** large, recent, India-specific data on how patients understand and act on reports. I treat that as an open question, not a settled fact.

## 4. Key insight
Two problems are being treated as one. Evidence points to (a) people struggling to **interpret** results and (b) abnormal results frequently going **unacted on**. Today's smart reports address (a), inside each lab's own ecosystem. Nobody visibly owns the loop between *"I understand"* and *"I did something"*, especially for people whose reports come from several labs.

*This is a hypothesis built from desk research and competitor review, not from my own interviews. Validating it is step one on the roadmap.*

## 5. Solution (MVP)
Upload any lab's report → confirm what we read → plain-language summary with severity → next step → follow-up reminders.

| Feature | MVP |
|---|---|
| Upload PDF/photo from any lab | Yes |
| Confirm extracted values | Yes |
| Plain-language explanations | Yes |
| Severity flagging | Yes |
| Next-step guidance | Yes |
| Follow-up reminders (day 7 and 14) | Yes |
| Hindi, family profiles | v1.1 |
| Trend tracking | v1.2 |
| Doctor booking | Not planned (competitors cover it) |

Screens: [`design/`](design/)

## 6. Key decisions and trade-offs
1. **Explain, don't diagnose.** Output is guidance with clear limits, which reduces medical and legal risk.
2. **Lab-agnostic over lab-integrated.** Harder extraction, but it is the clearest gap versus lab-owned smart reports.
3. **Follow-through over more explanation.** Explanations are commoditising, so the follow-up loop is the differentiator.
4. **Cut doctor booking.** Incumbents already bundle consults, and we would be competing on their strongest ground.

Scoring and rationale: [`04-prioritization.md`](04-prioritization.md)

## 7. Success metrics
North star: **% of abnormal reports followed by a recorded action within 14 days.** Pilot go/no-go thresholds: [`05-metrics.md`](05-metrics.md)

## 8. Risks
Medical liability, data privacy, extraction errors, false reassurance: [`06-risks.md`](06-risks.md)

## 9. What I would do next
1. Run the validation kit: 30+ survey responses and 8-10 interviews ([`01-research/`](01-research/)). If multi-lab usage (A1) or smart-report gaps (A5) are not supported, change the positioning.
2. Usability-test the prototype with 5-10 users ([`08-usability-test.md`](08-usability-test.md)).
3. Pilot with caregivers and one or two smaller labs.

## Repo guide
| Path | What it is |
|---|---|
| [`01-research/`](01-research/) | Desk research, assumptions register, validation kit (survey, script, interview guide), proto-personas |
| [`02-competitor-analysis.md`](02-competitor-analysis.md) | Sourced competitor teardown |
| [`03-prd.md`](03-prd.md) | Product requirements document |
| [`04-prioritization.md`](04-prioritization.md) | RICE scoring |
| [`05-metrics.md`](05-metrics.md) | Metrics and pilot thresholds |
| [`06-risks.md`](06-risks.md) | Risks and mitigations |
| [`07-roadmap-gtm.md`](07-roadmap-gtm.md) | Roadmap and go-to-market |
| [`08-usability-test.md`](08-usability-test.md) | Usability test plan and log |
| [`design/`](design/) | Wireframes (6 screens) and flow |
