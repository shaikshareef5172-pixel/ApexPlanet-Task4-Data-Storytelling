# Task 4 — Hypothesis Testing Summary

## Business question
Do average transaction sales differ between male and female customers?

## Hypotheses
- **H0 (null):** Mean male and female transaction sales are equal.
- **H1 (alternative):** Mean male and female transaction sales are different.

## Method
Two-sided Welch independent-samples t-test, with significance level **α = 0.05**. Welch's test does not assume equal group variances.

| Measure | Female | Male |
|---|---:|---:|
| Transactions | 489 | 511 |
| Mean sales | 136,883.21 | 141,807.34 |
| Standard deviation | 111,788.03 | 116,327.98 |

- Mean difference (male − female): **4,924.13**
- t statistic: **0.6826**
- p-value: **0.4950**
- 95% confidence interval: **[-9,231.58, 19,079.85]**

## Decision and interpretation
Since **p = 0.4950 > 0.05**, we **fail to reject H0**. The confidence interval includes zero. This dataset does not provide sufficient statistical evidence that average transaction sales differ between male and female customers.

This does not prove the means are exactly equal. The comparison is observational and does not show that gender causes sales differences.

## Business findings
- Dataset: 1,000 records and 12 original fields, dated 01 Jan 2025 to 01 Jan 2026.
- Total recorded sales: **139,399,439.65 dataset sales units**.
- Electronics is the highest-revenue category: **50,778,581.70** (about **36.4%**).
- Patna has the highest recorded city total: **19,285,966.89**.
- Missing values: **20 Age** and **13 City**.
- Exact duplicate rows: **0**.
- Repeated Order_ID occurrences beyond the first: **8**; there are 992 distinct IDs.

## Recommendations
1. Review Electronics at product level and compare revenue with cost, margin, returns, and inventory.
2. Investigate monthly changes and validate whether January 2026 is a partial period.
3. Validate repeated Order_ID values against the source system; do not delete them automatically.
4. Document a consistent approach for missing Age and City values.
5. Do not make gender-based business decisions from this non-significant observational test.
6. Run a controlled A/B test with a defined outcome and adequate sample size when testing causal business changes.

## Data limitations
- The workbook does not specify currency; amounts are dataset sales units.
- The gender comparison is observational, not causal.
- Repeated Order_ID values require source-system validation.
- January 2026 may be an incomplete period.
- Findings should not be generalized beyond the supplied dataset without additional evidence.
