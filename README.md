# Customer Behavior & Retention Analysis

## Project objective
Analyze customer transactions and engagement data to understand purchasing patterns, customer value, feedback, and churn. The project demonstrates an end-to-end analytics workflow using Python, PostgreSQL, and Power BI.

## Dataset
- 10,000 customer records
- 14 source columns
- 10 countries
- Date range in `last_purchase_date`: 2023-10-31 to 2025-10-27
- No missing values were found in the supplied file.

Source columns: `customer_id`, `age`, `gender`, `country`, `annual_income`, `spending_score`, `num_purchases`, `avg_purchase_value`, `membership_years`, `website_visits_per_month`, `cart_abandon_rate`, `churned`, `feedback_text`, `last_purchase_date`.

## Business questions
1. What is the overall customer churn rate?
2. Which spending segments have the highest and lowest churn?
3. Is website engagement associated with churn?
4. How does cart abandonment differ between churned and retained customers?
5. Which countries contribute the highest estimated customer value?
6. How do customer tenure and purchase behavior vary?
7. What feedback themes appear most often?
8. Which active customers may warrant proactive retention outreach?

## Tools and workflow
### Python
- Validate fields and data types; remove duplicate customer IDs.
- Engineer estimated customer value, recency, spending segments, engagement segments, and a simple feedback category.
- Generate KPI and segment summaries plus charts.
- Export an analysis-ready CSV for Power BI.

### SQL (PostgreSQL)
- Create a typed customer table.
- Query KPIs, spending cohorts, engagement, country performance, membership tenure, feedback frequency, and a rule-based at-risk customer list.

### Power BI
- Import the analysis-ready CSV from `outputs/customer_behavior_analysis_ready.csv` or the enriched file in `data/`.
- Build the measures listed in `power_bi/DAX_measures.md`.
- Follow the dashboard layout in `power_bi/Dashboard_Guide.md`.

## Run the Python analysis
1. Place the original uploaded CSV at `data/Customer_Transactions.csv` (the provided project copy is included).
2. Install dependencies: `pip install -r requirements.txt`
3. Run: `python python/customer_behavior_analysis.py`
4. Review generated files in `outputs/`.

## SQL setup
1. Create a PostgreSQL database.
2. Run `sql/01_create_table.sql`.
3. Import `data/Customer_Transactions.csv` into `customer_transactions` with headers enabled.
4. Run queries in `sql/02_analysis_queries.sql`.

## Important metric definitions and limitations
- **Churn rate:** `SUM(churned) / COUNT(*)`; `churned=1` means churned.
- **Estimated customer value:** `num_purchases * avg_purchase_value`. This is a proxy calculated from the supplied fields, not verified transaction-level revenue or lifetime value.
- **Recency:** days between each customer's last purchase and the latest `last_purchase_date` in the dataset (snapshot date). It is not measured against today's date.
- **Feedback category:** a transparent keyword-based positive/negative grouping for exploration only. It is not a trained sentiment model and should be validated before business use.
- **At-risk screening:** the SQL rule is a descriptive prioritization heuristic, not a churn prediction model.
- This dataset contains customer-level summary records, not individual transaction line items. Do not describe the estimated value as actual sales revenue.
- Correlations and group differences are descriptive and do not establish causation.
- Currency is not specified in the source; do not add a currency symbol or claim a currency.

## Suggested project extensions
- Train and validate a churn classification model (logistic regression / random forest) with a held-out test set and class-imbalance evaluation.
- Use a proper sentiment model or manually validated labels for customer feedback.
- If transaction-level dates and amounts become available, build cohort retention and true RFM analysis.
