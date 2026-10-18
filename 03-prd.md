# PRD: ReportWise MVP

**Author:** Anchita | **Status:** Draft v1 (hypothetical case study) | **Last updated:** December 2026

## 1. Background
Patients receive reports they find hard to interpret and many do not act on abnormal results. Large labs already offer smart reports inside their own ecosystems (see competitor analysis). Families with reports from several labs, and caregivers managing parents' reports, are not served by any single neutral product that also drives follow-up.

## 2. Goals
- **G1:** Users understand a report from *any* lab within 2 minutes of uploading
- **G2:** Users can tell which values need attention and why
- **G3:** Increase the share of abnormal reports followed by a recorded action within 14 days

## 3. Non-goals (MVP)
- Diagnosing conditions or naming diseases
- Recommending medication or doses
- Doctor booking, payments, lab test ordering
- Imaging reports (X-ray, MRI) and prescriptions

## 4. Target users
Primary: caregivers and people with reports from multiple labs. Secondary: first-time testers. See [personas](01-research/personas.md).

## 5. Differentiation
| vs. lab smart reports | vs. WhatsApp AI tools |
|---|---|
| Works on any lab's report | Structured severity and a follow-up loop, not just chat |
| Neutral, not tied to booking tests | Built-in privacy controls and deletion |
| Family view (v1.1) | Designed for reminders and tracking, not one-off answers |

## 6. User stories
| # | As a... | I want to... | So that... | Priority |
|---|---|---|---|---|
| 1 | patient | upload a PDF or photo from any lab | I don't type values manually | Must |
| 2 | patient | confirm the values you read | errors don't mislead me | Must |
| 3 | patient | see each value explained simply | I understand what it means | Must |
| 4 | patient | see which values are normal, borderline or need attention | I know where to focus | Must |
| 5 | patient | get a suggested next step | I know whether to see a doctor, retest or relax | Must |
| 6 | patient | get reminders to follow up | I actually do it | Must |
| 7 | patient | delete my data anytime | I stay in control | Must |
| 8 | caregiver | keep profiles for family members | I can manage reports in one place | v1.1 |
| 9 | patient | see trends across reports | I see if things improve | v1.2 |

## 7. Functional requirements
1. Accept PDF and image uploads from any lab; show clear errors for unsupported files
2. Extract test names, values, units and the reference range printed on that report
3. Require the user to review and correct extracted values before analysis
4. Classify each value as Normal / Borderline / Needs attention using **the report's own reference range**
5. Show a top summary ("X of Y values outside range") before detail
6. For each flagged value, show: what it measures, what a high or low value can mean, a common next step
7. Provide next-step options: talk to a doctor (with suggested urgency), retest, or no action
8. Offer follow-up reminders at day 7 and day 14 with a one-tap "done / not yet / need help" response
9. Show "not a diagnosis" messaging on every results screen
10. Allow deletion of a report and all derived data from Settings

## 8. Non-functional requirements
- Results in under 30 seconds for a typical report
- Encryption in transit and at rest; explicit consent before processing
- All explanation and next-step content reviewed by a qualified medical professional before launch
- Plain language targeted at roughly a Class 8 reading level

## 9. Flow
Landing + consent → upload → confirm values → summary → value detail → next steps → reminders. Wireframes: [design/](design/)

## 10. Success metrics
See [05-metrics.md](05-metrics.md).

## 11. Open questions
- How much variation in report formats can we handle at launch? (Start with the 3-5 most common formats from user uploads.)
- Who is the medical reviewer and how often is content re-reviewed?
- How do we handle values with no reference range printed?
- Build or buy extraction? (Evaluate accuracy and cost with 20 sample reports.)
- Is a WhatsApp-first experience better than an app for adoption?

## 12. Assumptions to validate
Full register with confidence and validation method: [`01-research/assumptions.md`](01-research/assumptions.md). Riskiest: A5 (upload trust), A4 (reminders change behaviour), A1 (multi-lab usage), A3 (smart reports are lab-locked).
