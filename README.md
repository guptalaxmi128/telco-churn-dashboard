
# Telco Customer Churn Analysis

Interactive dashboard analysing why telecom customers leave, built with Python, pandas and Plotly.

**Live dashboard:** https://laxmi-telco-churn-analysis.streamlit.app

![Dashboard Screenshot](dashboard1.png)

## Overview
Analysis of 7,043 telecom customers to find which customer groups churn the most. The overall churn rate is 26.5%.

## Key Findings
- Month-to-month customers churn at 42.7%, versus 2.8% for two-year contracts.
- Churn is highest in the first 12 months (47.4%) and falls to 9.5% after 48 months.
- Fiber optic customers churn at 41.9%, the highest of any internet service type.
- Customers with monthly bills above 70 churn more than those below.

## Recommendations
1. Provide onboarding support to new customers during their first 12 months.
2. Offer incentives to move month-to-month customers to longer plans.
3. Review Fiber optic pricing and service quality.

## Dashboard Features
- KPI cards: total customers and churn rate
- Four charts: churn by contract, tenure, internet service and monthly bill
- Sidebar filter by contract type

## Tools
Python, pandas, Plotly, Streamlit

## Files
- `app.py`: Streamlit dashboard
- `telco.ipynb`: analysis notebook
- `telco_churn.csv`: dataset
