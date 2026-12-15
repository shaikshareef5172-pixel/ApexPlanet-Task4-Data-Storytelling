# ApexPlanet Task 4 — Presentation Slides
## Data Storytelling & Statistical Validation

### Slide 1 — Title
**ApexPlanet Data Analytics Internship — Task 4**  
Data Storytelling & Statistical Validation  
Sales Dataset Analysis

### Slide 2 — Business objective and dataset
- Convert sales records into a clear, evidence-based business story.
- Dataset scope: 1,000 records and 12 original fields.
- Date range: 01 Jan 2025 to 01 Jan 2026.
- Total recorded sales: 139,399,439.65 dataset sales units.
- Workflow: data quality → business patterns → hypothesis test → recommendations.

### Slide 3 — Data quality
- Missing Age values: 20.
- Missing City values: 13.
- Exact duplicate rows: 0.
- Repeated Order_ID occurrences beyond the first: 8.
- Total_Sales agrees with Quantity × Unit_Price within rounding tolerance.
- Currency is not specified in the workbook.

### Slide 4 — Category performance
**Electronics is the highest-revenue category.**
- Recorded category sales: 50,778,581.70 dataset sales units.
- Share of total recorded sales: approximately 36.4%.
- Revenue does not equal profit; compare costs, discounts, returns, and margin.

### Slide 5 — Monthly and location snapshot
- Monthly sales change over the recorded period.
- Patna has the highest recorded city sales total: 19,285,966.89.
- 13 records have missing city information.
- January 2026 may be a partial period; verify before comparing it with full months.
- Treat trends as prompts for investigation, not automatic explanations.

### Slide 6 — Hypothesis and method
**Question:** Do average transaction sales differ between male and female customers?
- H0: group means are equal.
- H1: group means are different.
- Two-sided Welch independent-samples t-test.
- Significance level: α = 0.05.
- Female: n = 489; mean = 136,883.21.
- Male: n = 511; mean = 141,807.34.

### Slide 7 — Statistical result
- Mean difference (male − female): 4,924.13.
- t statistic: 0.6826.
- p-value: 0.4950.
- 95% confidence interval: [-9,231.58, 19,079.85].
- Decision: **fail to reject H0**.
- The data do not provide sufficient evidence of a difference in average transaction sales.

### Slide 8 — Recommendations
1. Review Electronics product-level profitability and stock availability.
2. Investigate monthly changes and confirm January 2026 completeness.
3. Validate repeated Order_ID values with the source-system owner.
4. Document missing-value handling for Age and City.
5. Avoid gender-based targeting decisions from this non-significant result.
6. Use controlled A/B testing for causal questions.

### Slide 9 — Limitations and conclusion
- Currency is not specified.
- The gender comparison is observational and cannot establish causality.
- Repeated IDs and missing fields require validation.
- Findings apply to the supplied dataset only.
- **Final message:** Electronics leads recorded category sales, while the gender comparison is not statistically significant. Focus next on profitability, data quality, and stronger experiments.
