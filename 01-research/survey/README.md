# Survey

1. Build the form from [`survey-form.md`](survey-form.md)
2. Export responses as CSV, rename columns to match [`responses-template.csv`](responses-template.csv), save as `responses.csv` in this folder (it is git-ignored on purpose, so raw responses stay private)
3. Run:
```
pip install -r requirements.txt
python analyze_survey.py
```
4. Results and charts appear in `results/`. Commit the aggregated `survey-results.md` and charts, not the raw CSV.
