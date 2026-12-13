# Product Line Profitability & Margin Performance Analysis for Nassau Candy Distributor

## Abstract
This study evaluates product- and division-level revenue, gross profit, margin, unit economics, and concentration using the supplied order dataset. Replace this paragraph with a concise summary of actual findings after running the analysis.

## 1. Introduction
Sales volume alone does not establish financial performance. The analysis distinguishes revenue scale from gross-profit contribution and margin efficiency.

## 2. Research Questions
1. Which products generate the greatest gross profit and gross margin?
2. Which high-revenue products have relatively weak margins?
3. How do divisions differ in revenue, gross profit, and weighted margin?
4. How concentrated are revenue and profit across products and regions?
5. Which products should be reviewed for pricing, sourcing, or cost improvements?

## 3. Dataset and Data Quality
Document the source, observation count, date coverage, column definitions, missing values, duplicates, invalid sales/units, and any transformations. Include the data-quality output produced by `analysis.py`.

## 4. Methodology
- Standardize column names and data types.
- Parse dates and convert numeric measures.
- Investigate missing values, duplicates, non-positive sales, and non-positive units.
- Calculate gross margin, profit per unit, revenue contribution, and profit contribution.
- Aggregate by product, division, month, region, and state where fields are available.
- Calculate cumulative contribution for Pareto analysis.
- Flag products below a documented margin threshold; treat the threshold as a screening rule, not an automatic discontinuation decision.

## 5. Results
Insert tables/charts generated from the dataset:
- KPI summary
- Top products by gross profit
- Products with high revenue and low margin
- Division revenue/profit/margin comparison
- Monthly trend
- Pareto concentration
- Cost vs sales / margin-risk review

## 6. Discussion
Explain what the results imply. Distinguish absolute profit from margin percentage and consider product mix, units, time period, and possible data limitations.

## 7. Recommendations
Make evidence-backed recommendations for pricing tests, supplier/cost review, promotional strategy, product portfolio review, and further investigation. Reference actual products and values only after analysis.

## 8. Limitations
Gross profit is treated as supplied in the dataset. Unless separately available, the analysis does not include all overhead, labor, warehousing, spoilage, or other operating expenses; therefore, gross profit is not net profit.

## 9. Conclusion
Summarize the strongest findings, business implications, and next steps using actual computed results.

## Reproducibility
Document Python version, packages, run command, SQL database/version, and Power BI model assumptions.
