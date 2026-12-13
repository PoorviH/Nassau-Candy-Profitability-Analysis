# Product Line Profitability and Margin Performance Analysis for Nassau Candy Distributor

## Abstract
This project evaluates product-level and division-level profitability using 10,194 transaction-line records from Nassau Candy Distributor. The analysis calculates sales, cost, gross profit, gross margin, profit per unit, and profit concentration, with quality checks on missing values, duplicates, financial consistency, and dates. Total sales are $141,783.63, total gross profit is $93,442.80, and the weighted gross margin is 65.91%. The Chocolate division contributes 95.06% of gross profit. A critical anomaly in shipping dates limits any reliable shipping-performance conclusions.

## 1. Introduction
The purpose is to identify which products and divisions generate the greatest gross profit, where margins may be at risk, and how concentrated profitability is across the portfolio.

## 2. Dataset and methodology
The provided CSV contains 10,194 records and 18 original fields covering orders, customers, geography, products, sales, units, gross profit, and cost. Order dates were parsed using day-first date interpretation based on the source format. Gross margin is calculated as gross profit divided by sales multiplied by 100. Profit per unit is gross profit divided by units. Product and division results are aggregated from line-level records. Pareto concentration is measured using cumulative gross profit share.

## 3. Results
### Overall performance
- Sales: $141,783.63
- Cost: $48,340.83
- Gross profit: $93,442.80
- Weighted gross margin: 65.91%
- Units sold: 38,654

### Product and division performance
The leading gross-profit product is Wonka Bar -Scrumdiddlyumptious, with $19,357.50 gross profit and 69.44% margin. The five highest-profit products contribute 95.06% of total gross profit. Chocolate accounts for 92.88% of sales and 95.06% of gross profit, showing a strong dependence on this division.

Kazookles has a gross margin of 7.69%, materially below the overall margin. This should be investigated by validating its recorded selling price, unit cost, and product-level data before making commercial decisions.

## 4. Data quality and limitations
No missing values or exact duplicate rows were identified. The financial identity Sales = Gross Profit + Cost holds within rounding tolerance. However, order dates span 2024–2025 while ship dates span 2026–2030. The median order-to-ship gap is 1274 days. These dates are implausible for ordinary order fulfillment and must be checked with the data owner. Shipping-delay, route-efficiency, and fulfillment claims are therefore excluded. Findings are descriptive and do not prove why margins differ.

## 5. Recommendations
1. Review Kazookles pricing and cost inputs first due to its very low recorded margin.
2. Protect availability and margin performance of the leading Chocolate products.
3. Review portfolio concentration and consider the business risk of relying on five products for roughly 95% of gross profit.
4. Validate the shipping-date fields before adding shipping or route-efficiency analysis.
5. Refresh this analysis after any source corrections and compare margins over time.

## 6. Conclusion
The dataset indicates strong overall gross profitability but high product/division concentration and a specific low-margin product requiring review. Data quality is generally good for core financial fields, but shipping dates are a major unresolved issue. The dashboard and exported analysis tables support follow-up investigation and management reporting.
