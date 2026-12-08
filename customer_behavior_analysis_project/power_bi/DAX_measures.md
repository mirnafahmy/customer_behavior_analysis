# Power BI DAX Measures

Assume the imported table is named `CustomerBehavior`.

```DAX
Total Customers =
DISTINCTCOUNT(CustomerBehavior[customer_id])

Churned Customers =
CALCULATE(
    [Total Customers],
    CustomerBehavior[churned] = 1
)

Retained Customers =
CALCULATE(
    [Total Customers],
    CustomerBehavior[churned] = 0
)

Churn Rate =
DIVIDE([Churned Customers], [Total Customers], 0)

Average Spending Score =
AVERAGE(CustomerBehavior[spending_score])

Average Purchase Count =
AVERAGE(CustomerBehavior[num_purchases])

Average Purchase Value =
AVERAGE(CustomerBehavior[avg_purchase_value])

Estimated Customer Value =
SUMX(
    CustomerBehavior,
    CustomerBehavior[num_purchases] * CustomerBehavior[avg_purchase_value]
)

Average Cart Abandonment =
AVERAGE(CustomerBehavior[cart_abandon_rate])

Average Website Visits =
AVERAGE(CustomerBehavior[website_visits_per_month])

Average Customer Tenure =
AVERAGE(CustomerBehavior[membership_years])

Average Estimated Customer Value =
AVERAGEX(
    CustomerBehavior,
    CustomerBehavior[num_purchases] * CustomerBehavior[avg_purchase_value]
)
```

Format `Churn Rate` and `Average Cart Abandonment` as percentages. Do not format estimated value as a currency until the dataset currency is confirmed.

## Calculated columns (optional)
Create these in Power BI if you import the raw CSV instead of the enriched output.

```DAX
Estimated Customer Value =
CustomerBehavior[num_purchases] * CustomerBehavior[avg_purchase_value]

Spending Segment =
SWITCH(
    TRUE(),
    CustomerBehavior[spending_score] <= 25, "Low",
    CustomerBehavior[spending_score] <= 50, "Below Average",
    CustomerBehavior[spending_score] <= 75, "Above Average",
    "High"
)

Engagement Segment =
SWITCH(
    TRUE(),
    CustomerBehavior[website_visits_per_month] <= 5, "Low",
    CustomerBehavior[website_visits_per_month] <= 15, "Moderate",
    CustomerBehavior[website_visits_per_month] <= 25, "High",
    "Very High"
)
```
