# Survey form (build in Google Forms, about 5 minutes)

**Use these exact option labels** so `analyze_survey.py` works without edits. Export responses as CSV, then rename the columns to the names in `responses-template.csv`.

Intro text: *"I'm a student researching how people understand medical test reports. Anonymous, no medical details needed, about 5 minutes."*

| # | Column name | Question | Type / options |
|---|---|---|---|
| 1 | age_group | Your age group | 18-24, 25-34, 35-44, 45-54, 55+ |
| 2 | city | Which city do you live in? | Short answer |
| 3 | tested_last_12m | Have you taken a blood or diagnostic test in the last 12 months? | Yes, No |
| 4 | report_format | How did you mostly receive the report? | PDF, WhatsApp image, App, Printed, Other |
| 5 | understanding_1_5 | How well did you understand your last report? | Scale 1 (not at all) to 5 (fully) |
| 6 | first_action | What did you do first after getting it? | Called/visited doctor, Googled it, Asked family or friends, Ignored it, Other |
| 7 | had_abnormal | Did your report have any values marked high or low? | Yes, No, Not sure |
| 8 | knew_which_abnormal | Did you know which values were abnormal and what they meant? | Yes, Partly, No |
| 9 | followed_up | Did you follow up with a doctor about them? | Yes, No, Not applicable |
| 10 | reason_not_followed_up | If not, why? | Short answer (optional) |
| 11 | anxiety_1_5 | How anxious did reading the report make you? | Scale 1 (not at all) to 5 (very) |
| 12 | manages_others_reports | Do you also handle reports for parents, spouse or children? | Yes, No |
| 13 | multi_lab | In the last 2 years, did you get reports from more than one lab or hospital? | Yes, No |
| 14 | used_smart_report | Have you used a lab's "smart report" or an AI tool to understand a report? | Yes, No, Not sure |
| 15 | smart_report_gap | If yes, what was missing or confusing? | Short answer (optional) |
| 16 | would_use | Would you use a tool that explains any lab's report and reminds you to follow up? | Yes, Maybe, No |
| 17 | trust_concern | What would worry you about using it? | Short answer |
| 18 | preferred_language | Preferred language for the explanation | English, Hindi, Other |

Questions 13-15 and 16 directly test the lab-agnostic and follow-through positioning.
