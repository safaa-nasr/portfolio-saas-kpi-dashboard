import pandas as pd

df = pd.read_csv("monthly_kpis.csv", parse_dates=["month"])
df["quarter"] = df["month"].dt.to_period("Q").astype(str)

last = (df.sort_values("month")
          .groupby(["company", "quarter"])
          .tail(1)[["company", "quarter", "mrr_egp", "cash_egp", "runway_months"]])
avg_burn = df.groupby(["company", "quarter"])["net_burn_egp"].mean().round(0).rename("avg_net_burn_egp")
q = last.set_index(["company", "quarter"]).join(avg_burn).reset_index()
q = q.sort_values(["company", "quarter"])
q["mrr_growth_qoq_pct"] = (q.groupby("company")["mrr_egp"].pct_change() * 100).round(1)
q["risk_flag"] = q["runway_months"].apply(lambda r: "LOW RUNWAY" if r < 6 else "ok")

q.to_csv("quarterly_summary.csv", index=False)

latest_q = q["quarter"].max()
cur = q[q["quarter"] == latest_q].sort_values("runway_months")
total_mrr = cur["mrr_egp"].sum()
print(f"Quarterly summary for {latest_q}")
print(f"Portfolio MRR at quarter end: {total_mrr:,.0f} EGP")
print(f"Companies with runway under 6 months: {(cur['risk_flag'] != 'ok').sum()}")
print("\nShortest runway:")
print(cur[["company", "runway_months", "risk_flag"]].head(3).to_string(index=False))
print("\nFastest MRR growth vs previous quarter:")
print(cur.sort_values("mrr_growth_qoq_pct", ascending=False)[["company", "mrr_growth_qoq_pct"]].head(3).to_string(index=False))
print("\nSaved quarterly_summary.csv")