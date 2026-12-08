# Customer Behavior & Retention Analysis

## Project Overview

This project analyzes customer purchasing behavior, engagement patterns, and churn to identify trends that can help businesses better understand their customers and improve retention strategies.

Using a dataset containing 10,000 customer records, I performed data cleaning, exploratory data analysis, customer segmentation, and churn analysis. I used Python, PostgreSQL, and Power BI to transform raw customer data into actionable business insights and developed an interactive dashboard to communicate the findings.

## Business Objectives

- Analyze customer purchasing patterns and spending behavior.
- Identify customer segments based on spending scores.
- Examine factors associated with customer churn.
- Evaluate customer engagement through website visits and cart abandonment.
- Compare customer distribution and estimated customer value across countries.
- Analyze customer feedback using keyword-based sentiment classification.
- Build an interactive dashboard to communicate key performance indicators (KPIs).

## Tools & Technologies

| Tool | Purpose |
|---|---|
| Python | Data cleaning, preprocessing, and exploratory data analysis |
| Pandas & NumPy | Data manipulation and calculations |
| Matplotlib | Data visualization |
| PostgreSQL | SQL queries and customer analysis |
| Power BI | Interactive dashboard development |

## Dataset

The dataset contains **10,000 customer records** and 14 original columns, including:

- Customer demographics: Age, gender, and country.
- Financial information: Annual income and spending score.
- Purchasing behavior: Number of purchases and average purchase value.
- Engagement: Website visits and cart abandonment rate.
- Customer retention: Membership years and churn status.
- Customer feedback: Text-based feedback.
- Purchase history: Last purchase date.

The dataset was checked for missing values and duplicate customer IDs before analysis.

## Project Workflow

### 1. Data Cleaning & Preparation — Python

- Inspected the dataset structure and data types.
- Checked for missing values and duplicate records.
- Validated data consistency.
- Prepared the dataset for exploratory analysis.

### 2. Exploratory Data Analysis — Python

Analyzed customer demographics, purchasing behavior, spending patterns, and engagement metrics.

Key metrics included:
- Average customer age.
- Average annual income.
- Average spending score.
- Average number of purchases.
- Average purchase value.
- Customer churn rate.

### 3. Customer Segmentation & Feature Engineering — Python

Created three customer spending segments using spending scores:

- **Low Spenders:** Scores from 1–25.
- **Medium Spenders:** Scores from 26–50.
- **High Spenders:** Scores from 51–100.

Also calculated estimated customer value using:

`Estimated Customer Value = Number of Purchases × Average Purchase Value`

This is an estimated value metric, not audited revenue or actual customer lifetime value.

### 4. SQL Analysis — PostgreSQL

Used PostgreSQL to perform additional business analysis, including:

- Overall customer KPIs.
- Customer segmentation.
- Estimated customer value by segment.
- Churn analysis.
- Customer comparisons across countries.
- Identification of potentially at-risk customers using heuristic criteria.
- Customer value rankings.

### 5. Interactive Dashboard — Power BI

Developed a four-page interactive dashboard:

**Page 1: Executive Overview**
- Total customers.
- Churn rate.
- Churned customers.
- Estimated customer value.
- Average spending score.
- Average purchase value.
- Customer distribution by country.
- Customer retention status.
- Churn rate by spending segment.

**Page 2: Customer Segmentation**
- Customer distribution across spending segments.
- Average purchases by spending segment.
- Estimated customer value by segment.
- Relationship between annual income and spending score.

**Page 3: Retention & Engagement**
- Churn rate by membership years.
- Cart abandonment by churn status.
- Website visits by churn status.
- Relationship between website visits and cart abandonment.

**Page 4: Customer Feedback & Geography**
- Customer distribution by country.
- Estimated customer value by country.
- Customer feedback sentiment distribution.
- Customer feedback categories by churn status.

## Key Findings

### Customer Overview

| KPI | Result |
|---|---:|
| Total Customers | 10,000 |
| Average Age | 44.05 |
| Average Spending Score | 50.92 |
| Average Purchases | 22.58 |
| Average Purchase Value | 47.45 |
| Overall Churn Rate | 10.90% |
| Estimated Customer Value | 11,065,776.09 |

### Customer Segmentation

| Spending Segment | Customers | Average Purchases | Churn Rate |
|---|---:|---:|---:|
| Low Spender | 2,417 | 18.62 | 23.96% |
| Medium Spender | 2,496 | 21.34 | 10.50% |
| High Spender | 5,087 | 25.06 | 4.89% |

**Insight:** Low-spending customers had a higher churn rate than medium- and high-spending customers. High-spending customers also had the highest average purchase frequency.

### Customer Engagement & Retention

| Metric | Retained Customers | Churned Customers |
|---|---:|---:|
| Average Website Visits | 15.96 | 12.49 |
| Average Cart Abandonment | 48.51% | 63.30% |
| Average Purchases | 23.19 | 17.53 |
| Average Membership Years | 6.52 | 4.87 |

**Insight:** Churned customers showed lower website engagement, higher cart abandonment, fewer purchases, and shorter membership duration.

## Business Recommendations

Based on the observed patterns:

1. **Improve retention among low-spending customers:** Explore targeted promotions and engagement campaigns.
2. **Reduce cart abandonment:** Investigate checkout friction and consider reminders for abandoned carts.
3. **Improve customer engagement:** Encourage repeat website visits through personalized offers and relevant recommendations.
4. **Strengthen customer loyalty:** Explore retention initiatives for customers with shorter membership durations.
5. **Monitor customer feedback:** Use feedback trends to identify areas where customer experience may need improvement.

## Limitations

- The analysis is based on observational data and does not establish causal relationships.
- Estimated customer value is calculated using purchase frequency multiplied by average purchase value; it is not actual customer lifetime value.
- At-risk customer identification uses heuristic criteria rather than a trained predictive model.
- Feedback sentiment categories are based on keyword matching and are approximate indicators, not predictions from a trained NLP model.
- Recency was calculated relative to the latest purchase date in the dataset.

## Skills Demonstrated

- Data Cleaning & Preprocessing
- Exploratory Data Analysis (EDA)
- Data Manipulation
- Customer Segmentation
- SQL Querying
- Churn Analysis
- KPI Development
- Data Visualization
- Dashboard Development
- Business Insight Generation

## Project Files

The repository can be organized as follows:

```text
Customer-Behavior-Retention-Analysis/
│
├── data/
│   └── customer_transactions.csv
│
├── notebooks/
│   └── customer_behavior_analysis.ipynb
│
├── sql/
│   └── customer_analysis.sql
│
├── powerbi/
│   └── Customer_Behavior_Retention_Analysis.pbix
│
├── screenshots/
│   ├── executive_overview.png
│   ├── customer_segmentation.png
│   ├── retention_engagement.png
│   └── feedback_geography.png
│
└── README.md
```

*Note: Add the files and screenshots you actually intend to publish. Check that you have permission to share the dataset before uploading it.*

## Conclusion

This project demonstrates an end-to-end data analytics workflow, from data preparation and analysis to SQL-based investigation and interactive dashboard development. It highlights how customer purchasing behavior, engagement, and churn patterns can be examined to support data-driven business decisions.
