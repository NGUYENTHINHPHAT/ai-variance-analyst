"""
Generate pre-computed demo outputs for GitHub showcase.
Run this after generating data to create sample reports and charts.
"""

import sys, os
sys.path.insert(0, "src")

import json
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots

from variance_engine import load_data, build_variance_report, compute_summary_metrics, get_top_variances

os.makedirs("outputs", exist_ok=True)

print("Loading data...")
df = load_data()
report = build_variance_report(df)
metrics = compute_summary_metrics(df)
top_vars = get_top_variances(report, n=12)

# ── 1. Save variance report CSV ───────────────────────────────────────────────
report.to_csv("outputs/variance_report_fy2024.csv", index=False)
print("✅ Saved outputs/variance_report_fy2024.csv")

# ── 2. Save summary metrics JSON ──────────────────────────────────────────────
with open("outputs/summary_metrics.json", "w") as f:
    json.dump(metrics, f, indent=2)
print("✅ Saved outputs/summary_metrics.json")

# ── 3. Save top variances JSON ────────────────────────────────────────────────
with open("outputs/top_variances.json", "w") as f:
    json.dump(top_vars, f, indent=2)
print("✅ Saved outputs/top_variances.json")

# ── 4. Generate sample AI report (static) ────────────────────────────────────
SAMPLE_REPORT = """## EXECUTIVE SUMMARY

Operating income is $403K (10.4%) below budget year to date. Revenue is $257K (2.0%) under 
budget and costs are $146K (1.6%) over. The main cause is SaaS revenue, which missed budget 
by $274K in Sales from July to September after a large customer cancelled and several new 
customers went live late. Marketing ran $87K over budget in Q3 and Sales travel ran $5K over 
in April. Both are expected, because the extra spending was approved after the budget was 
locked. Two cost overruns were not approved in advance: Cloud Infrastructure ($28K over in 
October and November) and Legal fees ($9K, or 64%, over in November). On the positive side, 
Professional Services revenue beat budget by 30.2% in October.

---

## DRIVER ATTRIBUTION

**1. Legal & Professional Fees — G&A — November 2024**
- Variance: +$9K (+64.0%) — CRITICAL — OVER_BUDGET
- Driver: A strategic partner reopened its contract, which required external counsel.  
  The flat $14K monthly budget covers the retainer, audit, and routine renewals only.
- Status: UNEXPECTED. This cost was not budgeted or approved in advance. The CFO should  
  confirm the scope and end date of the work.

**2. Travel & Entertainment — Sales — April 2024**
- Variance: +$5K (+52.9%) — CRITICAL — OVER_BUDGET
- Driver: The $9,240 budget assumed a one-day Sales Kickoff (SKO) at the San Jose office.  
  In March, after the budget was locked, the CFO approved up to $5,000 extra to hold it  
  in Las Vegas.
- Status: EXPECTED. The $4,892 overspend is within the approved amount. No action needed.

**3. Marketing & Advertising — Marketing — July 2024**
- Variance: +$38K (+44.5%) — CRITICAL — OVER_BUDGET
- Driver: Launch of the financial services brand campaign and a larger presence at the  
  NovaSummit conference. In June, after the budget was locked, the CEO and CFO approved  
  up to $90,000 extra for Q3, of which $40,000 was for July.
- Status: EXPECTED. July is within its approved amount, and so is the full quarter  
  ($87K of $90K). No action needed.

**4. Product Revenue (SaaS) — Sales — July & August 2024**
- Variance: -$202K (-20.2% and -23.4%) — HIGH — MISS
- Driver: A financial services customer (~$420K ARR) cancelled effective July 1 after being  
  acquired. That explains about $35K per month. The rest comes from new enterprise  
  customers that went live in October instead of July.
- Status: UNEXPECTED. SaaS revenue was back to within about 2% of budget in October and  
  November.

**5. Cloud Infrastructure — Engineering — October & November 2024**
- Variance: +$17K (+34.9%) and +$12K (+24.4%) — CRITICAL / HIGH — OVER_BUDGET
- Driver: A batch processing change in September triggered unexpected compute scaling in  
  October and November.
- Status: UNEXPECTED. This cost was not budgeted or approved in advance. November was lower  
  than October but still well over budget, so Engineering should confirm the fix.

**6. Professional Services Revenue — Sales — October 2024**
- Variance: +$37K (+30.2%) — CRITICAL — BEAT
- Driver: Q3 implementation projects finished and their revenue was recognized in October.
- Status: UNEXPECTED but favorable. Confirm how much is timing that will lower later months.

---

## RISK FLAGS

1. **Lost SaaS Customer:** The July cancellation removes about $420K of annual recurring  
   revenue. New customers have covered the gap so far, but the loss carries into FY2025.

2. **Cloud Cost Baseline:** If the October and November overruns continue, the $95K monthly  
   cloud budget is too low. The FY2025 budget should use the cost level after the migration.

3. **Legal Costs:** Legal fees spiked in both Q4 2023 and November 2024, each time from  
   one-off work that was not budgeted. Further partner negotiations could add cost in  
   December.

4. **Full-Year Forecast:** The full-year forecast for revenue is 2.1% below budget and the  
   forecast for costs is 1.6% above, so operating income is likely to finish below budget.

---

## RECOMMENDED ACTIONS

1. **Legal (CFO):** Review the November invoices and agree on a scope and end date for the  
   partner renegotiation.

2. **Cloud (CTO):** Confirm that the compute scaling issue is fixed and provide an expected  
   monthly cost for December and FY2025.

3. **SaaS Revenue (CRO):** Show which new customers replaced the lost revenue and list  
   renewals at risk in Q1.

4. **Forecast (FP&A):** Update the full-year forecast for SaaS revenue, cloud, and legal  
   before the next board package.
"""

with open("outputs/sample_ai_report.md", "w") as f:
    f.write(SAMPLE_REPORT)
print("✅ Saved outputs/sample_ai_report.md")

# ── 5. Generate charts as HTML ────────────────────────────────────────────────

# Chart 1: Variance heatmap
heat_data = df.groupby(["account_type", "period"]).apply(
    lambda g: pd.Series({
        "variance_pct": (g["actual_amount"].sum() - g["budget_amount"].sum()) / g["budget_amount"].sum() * 100
    })
).reset_index()
pivot = heat_data.pivot(index="account_type", columns="period", values="variance_pct")

fig1 = go.Figure(data=go.Heatmap(
    z=pivot.values,
    x=[p[-2:]+"/"+p[:4] for p in pivot.columns],
    y=pivot.index,
    colorscale=[[0,"#166534"],[0.5,"#0f172a"],[1,"#991b1b"]],
    zmid=0,
    text=np.round(pivot.values,1),
    texttemplate="%{text}%",
    textfont={"size":11,"color":"white"},
    colorbar=dict(title="Var %", tickfont=dict(color="#94a3b8")),
))
fig1.update_layout(
    title="FY2024 Budget Variance Heatmap by Account Type & Month",
    paper_bgcolor="#0f172a", plot_bgcolor="#0f172a",
    font=dict(color="#94a3b8", size=12),
    height=300,
)
fig1.write_html("outputs/chart_heatmap.html")
print("✅ Saved outputs/chart_heatmap.html")

# Chart 2: Top variances bar
top_df = report.head(10).copy()
colors = [{"CRITICAL":"#ef4444","HIGH":"#f97316","MEDIUM":"#eab308","LOW":"#22c55e"}[s]
          for s in top_df["severity"]]
fig2 = go.Figure(go.Bar(
    x=top_df["variance_pct"] * 100,
    y=[f"{r['account_name'][:25]} ({r['department_name'][:8]}) {r['period']}"
       for _, r in top_df.iterrows()],
    orientation="h",
    marker_color=colors,
    text=[f"{v:+.1f}%" for v in top_df["variance_pct"]*100],
    textposition="outside",
))
fig2.update_layout(
    title="Top 10 Flagged Variances by Severity",
    paper_bgcolor="#0f172a", plot_bgcolor="#0f172a",
    font=dict(color="#94a3b8"),
    xaxis=dict(gridcolor="#1e2d4a", title="Variance %"),
    height=420,
)
fig2.write_html("outputs/chart_top_variances.html")
print("✅ Saved outputs/chart_top_variances.html")

# Chart 3: SaaS revenue trend
saas = df[df["account_id"]=="4001"].groupby("period").agg(
    budget=("budget_amount","sum"),
    actual=("actual_amount","sum"),
    forecast=("forecast_amount","sum"),
).reset_index()
fig3 = go.Figure()
fig3.add_trace(go.Scatter(x=saas["period"],y=saas["budget"],name="Budget",
    line=dict(color="#60a5fa",dash="dash",width=2),mode="lines+markers"))
fig3.add_trace(go.Scatter(x=saas["period"],y=saas["actual"],name="Actual",
    line=dict(color="#f97316",width=3),mode="lines+markers",marker=dict(size=8)))
fig3.add_trace(go.Scatter(x=saas["period"],y=saas["forecast"],name="Forecast",
    line=dict(color="#a78bfa",dash="dot",width=2),mode="lines"))
fig3.update_layout(
    title="Product Revenue (SaaS) — Budget vs Actual vs Forecast FY2024",
    paper_bgcolor="#0f172a",plot_bgcolor="#0f172a",
    font=dict(color="#94a3b8"),
    yaxis=dict(gridcolor="#1e2d4a"),
    legend=dict(bgcolor="#0f172a",font=dict(color="#94a3b8")),
    height=380,
)
fig3.write_html("outputs/chart_saas_revenue.html")
print("✅ Saved outputs/chart_saas_revenue.html")

print(f"\n🎉 Demo outputs generated in /outputs/")
print(f"   - variance_report_fy2024.csv ({len(report)} flagged variances)")
print(f"   - summary_metrics.json")
print(f"   - top_variances.json")
print(f"   - sample_ai_report.md (pre-written executive report)")
print(f"   - 3 interactive HTML charts")
