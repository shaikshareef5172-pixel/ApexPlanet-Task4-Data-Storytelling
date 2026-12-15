# Task 4 — Video Presentation Script
**Target duration: approximately 6–6.5 minutes**

Replace **[Your Name]** before recording. Show the matching PowerPoint slide while explaining each section.

## 0:00–0:35 | Slide 1 — Introduction
Hello everyone. My name is [Your Name], and this is my Task 4 presentation for the ApexPlanet Data Analytics Internship. The topic is Data Storytelling and Statistical Validation. In this presentation, I will explain the business objective, summarize the important findings from the supplied sales dataset, present a hypothesis test, and finish with practical recommendations.

## 0:35–1:15 | Slide 2 — Business objective and dataset
The objective of this task is to convert data analysis into a clear business story and validate an important finding using statistics. I used the ApexPlanet Data Analytics Excel dataset. It contains 1,000 sales records and 12 original columns, including order date, customer details, city, product, category, quantity, unit price and total sales. The recorded dates range from January 2025 to January 2026. The total recorded sales are 139,399,439.65 dataset sales units. The workbook does not specify a currency, so I have not labelled these values as rupees or any other currency.

## 1:15–2:00 | Slide 3 — Data quality
Before presenting the business findings, I checked the data quality. I found 20 missing values in the Age column and 13 missing values in the City column. There are no fully duplicated rows, but some Order_ID values are repeated. In particular, one identifier appears nine times with different customer and order details. Therefore, I have treated this as an identifier-quality issue that needs source-system validation, rather than deleting those records automatically. I also checked the sales calculation, and Total_Sales agrees with Quantity multiplied by Unit_Price, allowing for small floating-point rounding differences.

## 2:00–2:55 | Slide 4 — Category performance
The first major business finding is that Electronics is the highest-revenue category. It contributes approximately 50.78 million dataset sales units, or about 36.4 percent of total recorded sales. Education is the next largest category by revenue. This suggests that Electronics deserves a deeper business review. However, revenue alone does not tell us which category is most profitable. A business should also compare product costs, discounts, returns, stock availability and profit margins before deciding where to invest more resources.

## 2:55–3:35 | Slide 5 — Monthly and location observations
The monthly sales chart shows that recorded sales change from month to month. We should investigate the reasons for these changes instead of assuming that they are caused by seasonality or marketing. The dataset also shows that Patna has the highest recorded city sales total among rows with a city value. There are 13 records with missing city information. In addition, the date range includes a small number of records in January 2026, so that month may be incomplete. These limitations should be considered before making comparisons.

## 3:35–5:05 | Slides 6 and 7 — Hypothesis testing
For statistical validation, I selected this business question: is average transaction sales different between male and female customers? My null hypothesis states that the two group means are equal. My alternative hypothesis states that the means are different. I used a two-sided Welch independent-samples t-test with a significance level of 0.05. Welch's test is suitable here because it does not require the two groups to have equal variances.

There are 489 female records, with an average transaction sales value of approximately 136,883.21. There are 511 male records, with an average of approximately 141,807.34. The observed difference, male minus female, is approximately 4,924.13 dataset sales units. However, the p-value is 0.4950, which is greater than 0.05. The 95 percent confidence interval for the difference runs from approximately negative 9,231.58 to positive 19,079.85, and it includes zero. Therefore, I fail to reject the null hypothesis.

In simple terms, this dataset does not provide sufficient statistical evidence that average transaction sales differ between the two gender groups. This does not prove that the averages are exactly equal, and it does not mean that gender causes sales performance.

## 5:05–6:05 | Slide 8 — Recommendations and conclusion
Based on the analysis, I recommend five actions. First, review Electronics at product level and include profit margins, returns and inventory availability. Second, investigate monthly sales changes and confirm whether January 2026 is a partial period. Third, validate repeated Order_ID values with the source system. Fourth, document how missing Age and City values should be handled. Fifth, avoid making gender-based business decisions from a result that is not statistically significant. If the business wants to test whether a new promotion or website change improves sales, it should run a controlled A/B test with a clear success measure and enough observations.

## 6:05–6:25 | Slide 9 — Closing
To conclude, this task helped me connect data quality, business storytelling and statistical testing. The key finding is that Electronics leads category revenue, while the gender comparison is not statistically significant. Thank you for watching my Task 4 presentation.

## Recording checklist
- Show the relevant slide while speaking.
- Replace [Your Name] before recording.
- Speak at a calm, clear pace and pause between slides.
- Do not describe the sales figures as INR because the workbook does not specify a currency.
- State the statistical decision accurately: **fail to reject H0**; do not claim that the groups are proven equal.
