# Nassau Candy Distributor — Profitability & Margin Analysis

## Objective
Analyze revenue, gross profit, gross margin, unit economics, product/division performance, profit concentration, and margin risks.

## Folder layout
- `streamlit_app.py` — interactive web dashboard
- `analysis.py` — reusable analysis pipeline that exports CSV results and a summary
- `sql/schema_and_analysis.sql` — MySQL schema and analytical queries
- `powerbi_dax_measures.txt` — starter DAX measures
- `research_paper_template.md` — research report template
- `executive_summary_template.md` — management summary template

## 1. Prepare the dataset
Download the official dataset from your project portal. Place the CSV in `data/nassau_candy.csv`, or upload it directly in the Streamlit sidebar.
Expected fields: `Sales`, `Gross Profit`, `Cost`, `Units`. Product, division and date fields enable additional analyses.

## 2. Set up Python
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
pip install -r requirements.txt
```

## 3. Run analysis
```bash
python analysis.py --input data/nassau_candy.csv --output outputs
```
The output directory will contain product/division/monthly tables when the necessary fields exist, data-quality counts, and `summary.md`.

## 4. Run dashboard
```bash
streamlit run streamlit_app.py
```
Upload the official CSV/Excel file in the sidebar if it is not in the default data folder.

## 5. SQL
Create/import `candy_orders` in MySQL 8+, adjusting column names/types to match the import wizard. Run queries in `sql/schema_and_analysis.sql`.

## 6. Power BI
Import the dataset or cleaned output CSV. Standardize field names to match `powerbi_dax_measures.txt`, create measures, then build:
- Overview: revenue, gross profit, margin, units; monthly revenue/profit
- Product profitability: product leaderboard and margin table
- Division performance: revenue vs profit, weighted margin by division
- Risk diagnostics: cost vs sales scatter, low-margin products
- Concentration: Pareto/cumulative contribution chart
Add Order Date, Division, Region and Product slicers.

## Analytical definitions
- Gross margin (%) = gross profit / sales × 100
- Profit per unit = gross profit / units
- Revenue contribution (%) = product sales / total sales × 100
- Profit contribution (%) = product gross profit / total gross profit × 100
- Weighted margin = total gross profit / total sales; this is not the same as the simple average of row margins.

## Important
Do not invent results. The final findings and recommendations must be generated from the actual dataset. Review negative profits as potential genuine losses rather than automatically deleting them. The portal's conclusion mentions shipping-route efficiency, but the primary stated project is product profitability; keep the analysis focused on product and division economics unless the mentor clarifies otherwise.
