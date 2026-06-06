# Customer Churn Analysis

## Project Overview

This beginner-friendly project analyzes customer behavior to identify factors that contribute to customer churn. The analysis uses a small sample dataset and simple statistics and visualizations built with Python, `pandas`, and `matplotlib`.

## Dataset Description

- File: customer_churn.csv
- Columns:
  - `CustomerID`: Unique identifier for each customer
  - `SubscriptionMonths`: How many months the customer has been subscribed
  - `LoginFrequency`: Average number of logins per month
  - `SupportTickets`: Number of support tickets raised
  - `Churn`: `Yes` if the customer churned, `No` if still active

The dataset contains 25 sample records for exploration and demonstration.

## Analysis Performed

- Loaded the dataset using `pandas`.
- Displayed summary statistics and sample rows.
- Counted churned vs active customers.
- Calculated average login frequency and support tickets for churned customers.
- Compared means of key features by churn label.
- Bucketed subscription duration and computed churn rates by bucket.
- Generated and saved three charts:
  - `churn_distribution.png` — distribution of churn vs active
  - `login_vs_churn.png` — login frequency comparison by churn (boxplot)
  - `support_vs_churn.png` — average support tickets by churn

## Key Findings (example)

- Customers with low login frequency are more likely to churn.
- Customers with more support tickets tend to have higher churn rates.
- Short subscription duration (new customers) shows higher churn probability.

These findings are illustrative for the sample dataset and show how simple metrics can guide retention efforts.

## Recommendations

- Target low-login customers with engagement campaigns.
- Improve support processes and follow up with users who open multiple tickets.
- Strengthen onboarding to reduce early churn among short-duration subscribers.

## How to run

1. Install dependencies (if needed):

```bash
pip install pandas matplotlib
```

2. Run the analysis script from the project folder:

```bash
python churn_analysis.py
```

3. Charts will be saved in the same folder:

- churn_distribution.png
- login_vs_churn.png
- support_vs_churn.png

## Expected Output (sample)

When you run `churn_analysis.py`, you will see printed output similar to:

- A data sample and summary statistics table
- Churn counts (e.g., `No: 13`, `Yes: 12`)
- Average login frequency and support tickets for churned customers
- Grouped means and churn rates by subscription bucket
- Final printed business insights and recommendations

And the three PNG files listed above will be created.

## Files

- [customer_churn.csv](customer_churn.csv)
- [churn_analysis.py](churn_analysis.py)
- `churn_distribution.png` (generated)
- `login_vs_churn.png` (generated)
- `support_vs_churn.png` (generated)
