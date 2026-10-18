# Metrics framework

These are the metrics I would instrument if the product were built. No baseline exists because there is no live product.

## North star
**% of reports with abnormal values that lead to a recorded follow-up action within 14 days** (user marks "booked a doctor", "retest planned", or "spoke to doctor").

## Funnel
| Stage | Metric |
|---|---|
| Acquisition | Landing → upload start rate |
| Activation | % of users who upload and reach the results screen |
| Understanding | Self-reported "I understood my report" (1-5) |
| Action | % of flagged users who choose a next step |
| Follow-through | Reminder response rate; % marking "done" by day 14 |
| Retention | % who return with another report within 90 days |

## Quality and trust
- Extraction accuracy: values correct without user edits
- % of sessions where the user edited values (signals extraction quality)
- Helpful / not helpful rating on explanations
- Reports flagged for medical review

## Guardrails (must not get worse)
- Self-reported anxiety after viewing results
- User reports of wrong or confusing information
- Deletion requests fulfilled within the stated time
- Share of users reporting they delayed care because of the app (zero tolerance)

## Pilot decision thresholds
These are go/no-go rules I would set *before* the pilot. They are proposed decision thresholds, not industry benchmarks, and should be revisited once a baseline is measured.

| Question | Continue if | Rethink if |
|---|---|---|
| Do users reach results? | Majority of uploaders see a summary | Most drop at upload or confirmation |
| Do people understand? | Average understanding 4 or higher | Below 3.5 |
| Do reminders help? | Follow-up rate in reminder group clearly above control group | No visible difference |
| Is extraction good enough? | Most users make few or no edits | Most users must fix several values |
| Is it safe? | No reported harm and anxiety not rising | Any care-delay report or rising anxiety |

## Experiments
1. **Reminders vs none.** Randomise new users into reminders on/off. Primary: follow-up action by day 14. Guardrail: anxiety score.
2. **Summary first vs full list first.** Primary: next-step selection rate.
3. **Severity wording.** "Needs attention" vs "Talk to a doctor soon". Primary: follow-up rate. Guardrail: anxiety.
