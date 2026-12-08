"""
Customer Behavior & Retention Analysis
Run from the project root:
    pip install -r requirements.txt
    python python/customer_behavior_analysis.py

Outputs are written to outputs/.
"""
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "Customer_Transactions.csv"
OUTPUT_DIR = ROOT / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA_PATH)
required = [
    "customer_id", "age", "gender", "country", "annual_income",
    "spending_score", "num_purchases", "avg_purchase_value",
    "membership_years", "website_visits_per_month",
    "cart_abandon_rate", "churned", "feedback_text", "last_purchase_date"
]
missing_cols = sorted(set(required) - set(df.columns))
if missing_cols:
    raise ValueError("Missing required columns: " + ", ".join(missing_cols))

# 1. Data quality checks and cleaning
df = df[required].copy()
df["last_purchase_date"] = pd.to_datetime(df["last_purchase_date"], errors="coerce")
numeric_cols = [
    "age", "annual_income", "spending_score", "num_purchases",
    "avg_purchase_value", "membership_years",
    "website_visits_per_month", "cart_abandon_rate", "churned"
]
for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.drop_duplicates(subset=["customer_id"])
df = df.dropna(subset=required)
df["gender"] = df["gender"].astype(str).str.strip().str.title()
df["country"] = df["country"].astype(str).str.strip()
df["feedback_text"] = df["feedback_text"].astype(str).str.strip()
df["churned"] = df["churned"].astype(int)

# Validate expected ranges rather than silently changing records.
valid = (
    df["age"].between(0, 120)
    & df["spending_score"].between(0, 100)
    & df["cart_abandon_rate"].between(0, 1)
    & df["churned"].isin([0, 1])
    & (df["num_purchases"] >= 0)
    & (df["avg_purchase_value"] >= 0)
)
df = df.loc[valid].copy()

# 2. Feature engineering
snapshot_date = df["last_purchase_date"].max()
df["recency_days"] = (snapshot_date - df["last_purchase_date"]).dt.days
df["estimated_customer_value"] = df["num_purchases"] * df["avg_purchase_value"]

df["spending_segment"] = pd.cut(
    df["spending_score"], [-1, 25, 50, 75, 100],
    labels=["Low", "Below Average", "Above Average", "High"]
).astype(str)

df["engagement_segment"] = pd.cut(
    df["website_visits_per_month"], [-1, 5, 15, 25, 30],
    labels=["Low", "Moderate", "High", "Very High"]
).astype(str)

negative_terms = r"poor|unhelpful|slow|not match|difficult|not be shopping|broke"
df["feedback_category"] = np.where(
    df["feedback_text"].str.contains(negative_terms, case=False, regex=True),
    "Negative", "Positive"
)

# 3. KPI summary
kpis = pd.DataFrame({
    "metric": [
        "total_customers", "churned_customers", "churn_rate",
        "average_age", "average_annual_income", "average_spending_score",
        "average_purchase_count", "average_purchase_value",
        "estimated_customer_value_total", "average_cart_abandon_rate"
    ],
    "value": [
        len(df), int(df["churned"].sum()), df["churned"].mean(),
        df["age"].mean(), df["annual_income"].mean(),
        df["spending_score"].mean(), df["num_purchases"].mean(),
        df["avg_purchase_value"].mean(), df["estimated_customer_value"].sum(),
        df["cart_abandon_rate"].mean()
    ]
})
kpis.to_csv(OUTPUT_DIR / "kpi_summary.csv", index=False)

# 4. Segment and country summaries
segment_summary = df.groupby("spending_segment", observed=False).agg(
    customers=("customer_id", "count"),
    churn_rate=("churned", "mean"),
    avg_purchases=("num_purchases", "mean"),
    avg_estimated_value=("estimated_customer_value", "mean")
).reset_index()
segment_summary.to_csv(OUTPUT_DIR / "spending_segment_summary.csv", index=False)

country_summary = df.groupby("country").agg(
    customers=("customer_id", "count"),
    churn_rate=("churned", "mean"),
    avg_spending_score=("spending_score", "mean"),
    estimated_value=("estimated_customer_value", "sum")
).reset_index().sort_values("estimated_value", ascending=False)
country_summary.to_csv(OUTPUT_DIR / "country_summary.csv", index=False)

feedback_summary = df.groupby("feedback_category").agg(
    feedback_count=("customer_id", "count"),
    customers=("customer_id", "nunique")
).reset_index()
feedback_summary.to_csv(OUTPUT_DIR / "feedback_summary.csv", index=False)

# 5. Export analysis-ready data
df.to_csv(OUTPUT_DIR / "customer_behavior_analysis_ready.csv", index=False)

# 6. Visualizations
plt.figure(figsize=(8, 5))
(df.groupby("spending_segment", observed=False)["churned"].mean() * 100).plot(kind="bar")
plt.title("Churn Rate by Spending Segment")
plt.xlabel("Spending Segment")
plt.ylabel("Churn Rate (%)")
plt.xticks(rotation=25, ha="right")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "churn_by_spending_segment.png", dpi=150)
plt.close()

plt.figure(figsize=(8, 5))
(df.groupby("engagement_segment", observed=False)["churned"].mean() * 100).plot(kind="bar")
plt.title("Churn Rate by Website Engagement")
plt.xlabel("Engagement Segment")
plt.ylabel("Churn Rate (%)")
plt.xticks(rotation=25, ha="right")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "churn_by_engagement.png", dpi=150)
plt.close()

plt.figure(figsize=(8, 5))
country_summary.sort_values("estimated_value").plot(
    x="country", y="estimated_value", kind="barh", legend=False, figsize=(8, 5)
)
plt.title("Estimated Customer Value by Country")
plt.xlabel("Estimated Value")
plt.ylabel("Country")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "estimated_value_by_country.png", dpi=150)
plt.close()

print("Analysis complete.")
print("Snapshot date used for recency:", snapshot_date.date())
print("Customers in analysis:", len(df))
print("Churn rate: {:.1%}".format(df["churned"].mean()))
print("Estimated customer value total: {:.2f}".format(df["estimated_customer_value"].sum()))
print("See the outputs/ folder for tables and charts.")
