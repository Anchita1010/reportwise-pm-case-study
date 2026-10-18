# Design

![Core flow](flow.png)

**Individual screens:** [`screens/`](screens/) | **Figma:** [add your link here]

These are low-fidelity wireframes with sample data. Rebuild them in Figma as a clickable prototype for usability testing.

| # | Screen | Purpose |
|---|---|---|
| 1 | Landing + consent | Set expectations, get explicit consent, state "not a diagnosis" |
| 2 | Upload | Accept any lab's report; reassure on privacy |
| 3 | Confirm values | Let the user check and fix extraction before analysis |
| 4 | Summary | Show the headline first: how many values need attention |
| 5 | Value detail | Explain one value: result vs range, meaning, common next step |
| 6 | Next steps | Turn understanding into action with reminders and sharing |

## Design principles
- Summary first, detail on demand
- Calm tone: amber for borderline, never alarming red
- Always show the original value and the lab's own range
- Plain language, large text, Hindi in v1.1
- Never name a disease or suggest a medicine

## Open design questions
- Should the experience live in WhatsApp rather than an app?
- How should an uncertain extraction be displayed?
- How much explanation is too much for an older user?
