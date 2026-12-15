# ApexPlanet Internship — Task 4
## Data Storytelling & Statistical Validation

This repository contains the Task 4 analysis of the supplied ApexPlanet sales dataset. It combines data-quality checks, business summaries, a statistical hypothesis test, recommendations, and a presentation outline.

### Dataset
- Expected workbook: `ApexPlanet_DataAnalytics_Dataset.xlsx`
- Worksheet: `Sales_Dataset`
- Scope reported in the prepared analysis: 1,000 records and 12 original columns.
- Date range: 1 January 2025 to 1 January 2026.
- The source workbook does **not** specify a currency. All values are therefore described as **dataset sales units**, not INR.

The source workbook is not included in this repository. Place your authorized copy beside `task4_analysis.py` before running the analysis.

### Key findings
- Total recorded sales: **139,399,439.65** dataset sales units.
- Highest-revenue category: **Electronics**, **50,778,581.70** (about **36.4%**).
- Highest recorded city total: **Patna**, **19,285,966.89**.
- Missing values: **20** in Age and **13** in City.
- Exact duplicate rows: **0**. Repeated Order_ID occurrences beyond the first: **8**; validate these IDs with the source system rather than deleting rows automatically.

### Statistical validation
Question: Do average transaction sales differ between male and female customers?

- H0: the group means are equal.
- H1: the group means differ.
- Test: two-sided Welch independent-samples t-test, alpha = 0.05.
- Female: n = 489, mean = 136,883.21.
- Male: n = 511, mean = 141,807.34.
- Male minus female mean difference: 4,924.13.
- t = 0.6826; p = 0.4950.
- 95% confidence interval: [-9,231.58, 19,079.85].

**Conclusion:** Fail to reject H0. The dataset does not provide sufficient statistical evidence of a difference in average transaction sales between the two groups. This is not proof that the means are identical and does not establish causation.

### Repository contents
- `task4_analysis.py` — reproducible Python analysis and chart generation.
- `hypothesis_testing_summary.md` — hypotheses, method, result, interpretation, limitations.
- `presentation_slides.md` — slide-by-slide presentation content.
- `video_script.md` — approximately 6–6.5 minute narration script.
- `requirements.txt` — Python dependencies.

### Run the project
Use Python 3.10 or newer.

```bash
python -m pip install -r requirements.txt
python task4_analysis.py
```

The script writes CSV summaries, a text hypothesis report, and PNG charts to `task4_output/`.

### Recommendations
1. Review Electronics at product level using margin, cost, returns, and stock availability—not revenue alone.
2. Investigate monthly fluctuations and verify whether January 2026 is a partial period.
3. Validate repeated Order_ID values with the source-system owner.
4. Document how missing Age and City values should be treated.
5. Avoid gender-based targeting decisions based on this non-significant observational test. Use a controlled experiment for causal questions.

### Limitations
- The workbook does not specify currency.
- The analysis is observational and cannot establish causality.
- Repeated Order_ID values need source-system validation.
- January 2026 may be an incomplete period.
- Findings describe only the supplied dataset.
