# Nassau Candy Distributor — Initial Findings

## Dataset
- Source file: `Nassau Candy Distributor.csv`
- Rows: 10,194; source columns: 25
- Order dates: 2024-01-02 to 2025-12-31
- Unique products: 15
- Unique orders: 8,549
- Unique customers: 5,044

## Overall profitability
- Total sales: $141,783.63
- Total cost: $48,340.83
- Total gross profit: $93,442.80
- Overall gross margin: 65.91%
- Units sold: 38,654

## Key findings
1. **Chocolate is the core business.** It represents 92.88% of sales and 95.06% of gross profit.
2. **Profit is highly concentrated.** The five leading products by gross profit contribute 95.06% of all gross profit.
3. **Top profit contributor:** Wonka Bar -Scrumdiddlyumptious generated $19,357.50 gross profit, a 69.44% gross margin.
4. **Margin-risk product:** Kazookles has $92.75 gross profit on $1,205.75 sales, only 7.69% gross margin. Investigate price, product cost, and data definitions before taking action.
5. **Division margin comparison:** Chocolate 67.45%; Other 44.84%; Sugar 66.61%. Sugar has only 40 rows, so its result should be interpreted cautiously.

## Data quality warning
- No missing values or exact duplicate rows were found.
- Sales equals Gross Profit + Cost for all rows within rounding tolerance.
- **Shipping dates need source verification:** order dates are in 2024–2025, while all ship dates fall between 2026-06-30 and 2030-06-28. Every record has a ship date more than 30 days after the order date; the median gap is 1274 days. Do not report shipping efficiency or shipping delays as business conclusions until this is corrected or confirmed by the data owner.

## Recommendation
Prioritize review of low-margin products (especially Kazookles), protect the strong Chocolate product portfolio, and validate shipping dates before doing shipping-route or fulfillment analysis. The figures above are descriptive and do not establish the cause of margin differences.
