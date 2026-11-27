# Portfolio KPI Dashboard

A Power BI dashboard and a Python script that turn monthly KPI data for a portfolio of 8 startups into a quarterly summary.

## What it shows
- Portfolio MRR: 582K EGP (Q4 2025)
- Cash runway by company
- MRR trend by month and company

## Key findings (Q4 2025)
- Fastest MRR growth vs Q3: FarmLink (+23.9%), Nilepay (+16.3%), MedNote (+15.0%)
- 6 of 8 companies have less than 6 months of runway
- Shortest runway: Nilepay (0.9 months), Cairo Cart (1.0), SoukAI (1.9)

## Files
- `monthly_kpis.csv`: monthly KPI data per company (sample data)
- `quarterly_summary.py`: calculates quarterly MRR growth and runway, and saves `quarterly_summary.csv`
- `Portfolio_Analytics.pdf`: the Power BI dashboard

## How to run
```
python quarterly_summary.py
```

## Tools
Power BI, Python
