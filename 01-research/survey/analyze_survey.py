"""Summarise survey responses and draw charts.

Usage:
    python analyze_survey.py                       # reads responses.csv next to this script
    python analyze_survey.py --input my.csv --out results

Output: survey-results.md and PNG charts in the output folder.
Column names must match responses-template.csv (see survey-form.md).
"""
import argparse, os
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

p = argparse.ArgumentParser()
here = os.path.dirname(os.path.abspath(__file__))
p.add_argument("--input", default=os.path.join(here, "responses.csv"))
p.add_argument("--out", default=os.path.join(here, "results"))
a = p.parse_args()
os.makedirs(a.out, exist_ok=True)

df = pd.read_csv(a.input)
n = len(df)
if n == 0:
    raise SystemExit("No responses found.")

def col(name):
    return df[name].dropna() if name in df.columns else pd.Series(dtype=object)

def pct(mask_count, base):
    return "n/a" if base == 0 else f"{100*mask_count/base:.0f}% ({mask_count}/{base})"

def share(name, value, base_filter=None):
    s = col(name)
    if base_filter is not None:
        s = s[base_filter.reindex(s.index, fill_value=False)]
    return pct((s == value).sum(), len(s))

def bar(series, title, fname, horizontal=True):
    if series.empty: return
    vc = series.value_counts()
    fig, ax = plt.subplots(figsize=(7, 3.6))
    (vc.sort_values().plot.barh if horizontal else vc.plot.bar)(ax=ax, color="#0F766E")
    ax.set_title(title); ax.set_xlabel("Respondents") if horizontal else ax.set_ylabel("Respondents")
    for sp in ("top", "right"): ax.spines[sp].set_visible(False)
    fig.tight_layout(); fig.savefig(os.path.join(a.out, fname), dpi=150); plt.close(fig)

abn = df["had_abnormal"] == "Yes" if "had_abnormal" in df else pd.Series(False, index=df.index)
under = pd.to_numeric(df.get("understanding_1_5"), errors="coerce")
anx = pd.to_numeric(df.get("anxiety_1_5"), errors="coerce")

lines = [f"# Survey results (n = {n})", "",
 "| Metric | Result |", "|---|---|",
 f"| Understood their report well (4-5 of 5) | {pct(int((under>=4).sum()), int(under.notna().sum()))} |",
 f"| Average understanding (1-5) | {under.mean():.1f} |" if under.notna().any() else "| Average understanding | n/a |",
 f"| Average anxiety (1-5) | {anx.mean():.1f} |" if anx.notna().any() else "| Average anxiety | n/a |",
 f"| Googled first | {share('first_action','Googled it')} |",
 f"| Had abnormal values | {share('had_abnormal','Yes')} |",
 f"| Knew which values were abnormal (among those with abnormal values) | {share('knew_which_abnormal','Yes',abn)} |",
 f"| Followed up with a doctor (among those with abnormal values) | {share('followed_up','Yes',abn)} |",
 f"| Reports from more than one lab or hospital (H1) | {share('multi_lab','Yes')} |",
 f"| Used a smart report or AI explainer (H2) | {share('used_smart_report','Yes')} |",
 f"| Handle reports for others (caregivers, H4) | {share('manages_others_reports','Yes')} |",
 f"| Would use the proposed tool (Yes) | {share('would_use','Yes')} |",
 f"| Would use the proposed tool (Yes or Maybe) | {pct(int(col('would_use').isin(['Yes','Maybe']).sum()), len(col('would_use')))} |",
 ""]

# H3 gap: understood vs followed up
if {"knew_which_abnormal", "followed_up"} <= set(df.columns):
    sub = df[abn]
    if len(sub):
        knew = sub[sub["knew_which_abnormal"] == "Yes"]
        lines += ["## Follow-through gap (H3)",
                  f"Among respondents with abnormal values who *knew* what was abnormal (n={len(knew)}), "
                  f"{share('followed_up','Yes', pd.Series(df.index.isin(knew.index), index=df.index))} followed up.", ""]

# caregiver comparison (H4)
if {"manages_others_reports", "anxiety_1_5"} <= set(df.columns):
    g = df.assign(anx=anx).groupby("manages_others_reports")["anx"].agg(["count", "mean"]).round(1)
    lines += ["## Caregivers vs others: average anxiety (H4)", g.to_markdown(), ""]

for name, label in [("reason_not_followed_up", "Why people did not follow up"),
                    ("smart_report_gap", "What was missing in smart reports"),
                    ("trust_concern", "Trust concerns")]:
    s = col(name).astype(str).str.strip()
    s = s[s != ""]
    if len(s):
        lines += [f"## {label} (raw answers, code these into themes by hand)"] + [f"- {x}" for x in s.head(40)] + [""]

bar(col("first_action"), "First action after getting a report", "first_action.png")
bar(col("knew_which_abnormal"), "Knew which values were abnormal", "knew_abnormal.png", horizontal=False)
bar(col("followed_up"), "Followed up with a doctor", "followed_up.png", horizontal=False)
bar(col("multi_lab"), "Reports from more than one lab or hospital", "multi_lab.png", horizontal=False)
bar(col("used_smart_report"), "Used a smart report or AI explainer", "used_smart_report.png", horizontal=False)

with open(os.path.join(a.out, "survey-results.md"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(lines))
print("\n".join(lines[:22]))
print(f"\nSaved results and charts to {a.out}")
