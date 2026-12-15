"""
ApexPlanet Data Analytics Internship — Task 4
Data storytelling and statistical validation.

Input:
  ApexPlanet_DataAnalytics_Dataset.xlsx
  Sheet: Sales_Dataset

Install:
  python -m pip install -r requirements.txt

Run:
  python task4_analysis.py

Outputs:
  task4_output/*.csv, *.txt, and *.png

The workbook does not specify a currency. Values are reported as dataset
sales units. The gender comparison is observational, not causal.
"""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
import matplotlib.pyplot as plt

INPUT_FILE = Path("ApexPlanet_DataAnalytics_Dataset.xlsx")
SHEET_NAME = "Sales_Dataset"
OUT = Path("task4_output")
OUT.mkdir(exist_ok=True)

if not INPUT_FILE.exists():
    raise FileNotFoundError(
        f"Place {INPUT_FILE.name} in the project folder before running this script."
    )

df = pd.read_excel(INPUT_FILE, sheet_name=SHEET_NAME)

required = {
    "Order_ID", "Order_Date", "Gender", "Age", "City",
    "Product", "Category", "Quantity", "Unit_Price", "Total_Sales"
}
missing_columns = required.difference(df.columns)
if missing_columns:
    raise ValueError(f"Missing required columns: {sorted(missing_columns)}")

df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")
for col in ["Gender", "City", "Product", "Category"]:
    df[col] = df[col].astype("string").str.strip()
for col in ["Age", "Quantity", "Unit_Price", "Total_Sales"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Data quality
quality = pd.DataFrame({
    "missing_values": df.isna().sum(),
    "data_type": df.dtypes.astype(str)
})
quality.to_csv(OUT / "data_quality_summary.csv")

exact_duplicates = int(df.duplicated().sum())
duplicate_order_ids = int(df["Order_ID"].duplicated().sum())
unique_order_ids = int(df["Order_ID"].nunique())
sales_check = df["Quantity"] * df["Unit_Price"]
sales_match = np.isclose(
    df["Total_Sales"].fillna(np.nan),
    sales_check.fillna(np.nan),
    rtol=1e-9,
    atol=1e-6,
    equal_nan=True
)
sales_mismatch_count = int((~sales_match).sum())

# Descriptive summaries
total_sales = float(df["Total_Sales"].sum())
average_transaction = float(df["Total_Sales"].mean())

category_summary = (
    df.groupby("Category", dropna=False)["Total_Sales"]
      .agg(transaction_count="count", total_sales="sum", average_sales="mean")
      .sort_values("total_sales", ascending=False)
)
city_summary = (
    df.groupby("City", dropna=False)["Total_Sales"]
      .agg(transaction_count="count", total_sales="sum", average_sales="mean")
      .sort_values("total_sales", ascending=False)
)
monthly_sales = (
    df.dropna(subset=["Order_Date"])
      .groupby(df.dropna(subset=["Order_Date"])["Order_Date"].dt.to_period("M"))["Total_Sales"]
      .sum().rename_axis("month").reset_index()
)
monthly_sales["month"] = monthly_sales["month"].astype(str)

category_summary.to_csv(OUT / "sales_by_category.csv")
city_summary.to_csv(OUT / "sales_by_city.csv")
monthly_sales.to_csv(OUT / "monthly_sales.csv", index=False)

# Welch two-sample t-test
gender = df["Gender"].str.lower()
female = df.loc[gender == "female", "Total_Sales"].dropna()
male = df.loc[gender == "male", "Total_Sales"].dropna()

if len(female) < 2 or len(male) < 2:
    raise ValueError("At least two non-missing sales values are required in each gender group.")

test = stats.ttest_ind(male, female, equal_var=False)
mean_difference = float(male.mean() - female.mean())
se = np.sqrt(male.var(ddof=1) / len(male) + female.var(ddof=1) / len(female))
df_welch = (
    (male.var(ddof=1) / len(male) + female.var(ddof=1) / len(female)) ** 2
    / (
        (male.var(ddof=1) / len(male)) ** 2 / (len(male) - 1)
        + (female.var(ddof=1) / len(female)) ** 2 / (len(female) - 1)
    )
)
ci_low, ci_high = stats.t.interval(
    0.95, df_welch, loc=mean_difference, scale=se
)
alpha = 0.05
decision = "Reject H0" if test.pvalue < alpha else "Fail to reject H0"

summary = f"""TASK 4 — HYPOTHESIS TESTING SUMMARY

Question:
Do average transaction sales differ between male and female customers?

H0: Mean male and female transaction sales are equal.
H1: Mean male and female transaction sales are different.
Test: Two-sided Welch independent-samples t-test
Significance level: {alpha:.2f}

Female: n={len(female)}, mean={female.mean():.2f}, SD={female.std(ddof=1):.2f}
Male:   n={len(male)}, mean={male.mean():.2f}, SD={male.std(ddof=1):.2f}
Difference (male - female): {mean_difference:.2f}
t statistic: {test.statistic:.4f}
Welch degrees of freedom: {df_welch:.2f}
p-value: {test.pvalue:.4f}
95% confidence interval: [{ci_low:.2f}, {ci_high:.2f}]
Decision at alpha=0.05: {decision}

DATA QUALITY
Rows: {len(df)}
Exact duplicate rows: {exact_duplicates}
Unique Order_ID values: {unique_order_ids}
Repeated Order_ID occurrences beyond first: {duplicate_order_ids}
Missing Age: {int(df['Age'].isna().sum())}
Missing City: {int(df['City'].isna().sum())}
Quantity × Unit_Price mismatches: {sales_mismatch_count}

CURRENCY
The source workbook does not specify a currency. Amounts are reported as
dataset sales units, not labelled INR or any other currency.
"""
(OUT / "hypothesis_testing_summary.txt").write_text(summary, encoding="utf-8")

# Charts
plt.figure(figsize=(9, 5))
category_summary["total_sales"].sort_values().plot(kind="barh")
plt.title("Total Sales by Category")
plt.xlabel("Total sales (dataset sales units)")
plt.ylabel("Category")
plt.tight_layout()
plt.savefig(OUT / "sales_by_category.png", dpi=180)
plt.close()

plt.figure(figsize=(10, 5))
plt.plot(monthly_sales["month"], monthly_sales["Total_Sales"], marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total sales (dataset sales units)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig(OUT / "monthly_sales_trend.png", dpi=180)
plt.close()

plt.figure(figsize=(8, 5))
city_plot = city_summary.drop(index=pd.NA, errors="ignore")["total_sales"].sort_values().tail(10)
city_plot.plot(kind="barh")
plt.title("Top 10 Cities by Total Sales")
plt.xlabel("Total sales (dataset sales units)")
plt.ylabel("City")
plt.tight_layout()
plt.savefig(OUT / "top_cities_sales.png", dpi=180)
plt.close()

print(summary)
print(f"\nOutputs saved to: {OUT.resolve()}")
