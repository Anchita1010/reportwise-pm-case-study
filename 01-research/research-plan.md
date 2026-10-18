# Validation plan

**Status: planned, not yet run.** This is the kit to turn the assumptions in [`assumptions.md`](assumptions.md) into evidence.

**Goal:** understand how people read, interpret and act on diagnostic reports, and test whether lab-owned smart reports leave a gap for people with reports from several sources.

**Target:** 30+ survey responses, 8-10 interviews. Mix of ages (20s to 60s), at least 3 caregivers, and at least 3 people who have used a lab's smart report or an AI explainer.

**Where to find people:** family, college, WhatsApp groups, LinkedIn, local community groups, relatives in other cities.

## Hypotheses to test
| # | Hypothesis (see assumptions) | Evidence that supports it | Evidence that kills it |
|---|---|---|---|
| H1 | Many people get reports from more than one lab or hospital | Majority say yes to `multi_lab` | Most use a single lab |
| H2 | People who got a smart report still had unanswered questions | Clear gaps named in `smart_report_gap` | Smart report users are satisfied |
| H3 | People who understand a report still often don't follow up | Large gap between `knew_which_abnormal` and `followed_up` | Follow-up rate is already high |
| H4 | Caregivers manage reports across places and struggle most | Caregivers report scattered reports and anxiety | Caregivers are no worse off |

If H1 or H2 fails, the positioning needs to change. That is a legitimate and valuable finding, so write it up honestly.

## Method
1. Survey (Google Form): [`survey/survey-form.md`](survey/survey-form.md)
2. Interviews, 20 minutes each: guide below, notes in [`interview-notes-template.md`](interview-notes-template.md)
3. Analysis: run [`survey/analyze_survey.py`](survey/analyze_survey.py), then synthesise in [`synthesis.md`](synthesis.md)

## Interview guide
- Walk me through the last time you got a lab report. What happened next?
- What did you do when you saw a value marked high or low?
- Who did you ask for help? What did they tell you?
- Have you used a smart report or an AI tool to understand a report? What was good, what was missing?
- Do you keep reports from different labs in one place? How?
- Have you ever delayed or skipped a follow-up? Why?
- What would make you trust or distrust an app explaining your results?
- (Caregivers) How do you track your parent's reports and what do you do when something looks off?

## Ethics
Get consent, do not collect names, health conditions or medical details. Ask about *behaviour*, not diagnoses. Say clearly that participation is voluntary.
