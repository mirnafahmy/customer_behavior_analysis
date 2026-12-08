# Power BI Dashboard Guide

## Data import
1. Run the Python script first.
2. In Power BI Desktop, select **Get Data > Text/CSV**.
3. Import `outputs/customer_behavior_analysis_ready.csv`.
4. Rename the table to `CustomerBehavior`.
5. Confirm `last_purchase_date` is Date, `churned` is Whole Number, and rates are Decimal Number.
6. Create measures from `DAX_measures.md`.

## Page 1 — Executive Overview
**Purpose:** Give a quick view of customer health.

- KPI cards: Total Customers, Churn Rate, Churned Customers, Estimated Customer Value, Average Spending Score.
- Bar chart: Customer count by country.
- Donut chart: Churned vs. retained customers.
- Column chart: Churn rate by spending segment.
- Slicers: Country, Gender, Spending Segment.

## Page 2 — Customer Segmentation
- Bar chart: Customer count by Spending Segment.
- Clustered column chart: Average purchases by Spending Segment.
- Bar chart: Churn rate by Engagement Segment.
- Scatter chart: Annual Income vs. Spending Score; size = Estimated Customer Value; legend = Spending Segment.
- Slicers: Country, Age, Gender.

## Page 3 — Retention & Engagement
- KPI cards: Churn Rate, Average Website Visits, Average Cart Abandonment, Average Customer Tenure.
- Clustered bar chart: Average cart abandonment by churn status.
- Column chart: Churn rate by membership years.
- Scatter chart: Website visits vs. cart abandonment; legend = churn status.
- Table: Active customers with low spending score, low visits, and high cart abandonment (use the SQL at-risk rule or equivalent Power BI filters).

## Page 4 — Customer Feedback & Geography
- Bar chart: Feedback text by number of customers.
- Stacked bar: Feedback category by churn status.
- Map (optional): Customer count by country, if the country field is categorized correctly.
- Bar chart: Estimated customer value by country.

## Design recommendations
- Use a consistent 16:9 page size.
- Keep a restrained 2–3 color palette and clear labels.
- Use percentage formatting for churn and abandonment.
- Add a tooltip explaining that estimated customer value is a proxy.
- Add a note: “Data is customer-level summary data; values are estimates, not audited sales.”

## Suggested narrative for dashboard
“Customer retention varies substantially across spending and engagement segments. Lower-spending customers show a higher observed churn rate, while customers with stronger website engagement and lower cart abandonment tend to have lower churn. The dashboard helps stakeholders prioritize segments for further investigation and retention campaigns.”
