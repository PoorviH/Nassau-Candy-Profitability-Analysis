import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Nassau Candy | Profitability", page_icon="🍬", layout="wide")
st.title("🍬 Nassau Candy Distributor")
st.subheader("Product Line Profitability & Margin Performance")
st.caption("Interactive analytics dashboard • Upload the project dataset to begin")

@st.cache_data
def load_data(file):
    if hasattr(file, "name"):
        name = file.name.lower()
        if name.endswith(".xlsx") or name.endswith(".xls"):
            return pd.read_excel(file)
        return pd.read_csv(file)
    p = Path(file)
    return pd.read_excel(p) if p.suffix.lower() in [".xlsx", ".xls"] else pd.read_csv(p)

uploaded = st.sidebar.file_uploader("Upload dataset (CSV or Excel)", type=["csv", "xlsx", "xls"])
default_path = Path("data/nassau_candy.csv")
if uploaded is not None:
    raw = load_data(uploaded)
elif default_path.exists():
    raw = load_data(str(default_path))
else:
    st.info("Upload your Nassau Candy dataset using the sidebar. The dashboard will populate from the actual data.")
    st.markdown("""
    **Expected fields:** Order Date, Division, Product Name, Sales, Units, Gross Profit, Cost.

    Optional fields include Order ID, Ship Date, Ship Mode, Region, State/Province, City, Product ID, and Customer ID.
    """)
    st.stop()

raw.columns = [str(c).strip() for c in raw.columns]
required = ["Sales", "Gross Profit", "Cost", "Units"]
missing = [c for c in required if c not in raw.columns]
if missing:
    st.error(f"Missing required columns: {', '.join(missing)}. Please check the dataset field names.")
    st.write("Columns found:", list(raw.columns))
    st.stop()

df = raw.copy()
for c in ["Sales", "Gross Profit", "Cost", "Units"]:
    df[c] = pd.to_numeric(df[c].astype(str).str.replace(",", "", regex=False).str.replace("$", "", regex=False), errors="coerce")
for c in ["Order Date", "Ship Date"]:
    if c in df.columns:
        df[c] = pd.to_datetime(df[c], errors="coerce")
for c in ["Division", "Product Name", "Region", "State/Province", "City"]:
    if c in df.columns:
        df[c] = df[c].astype("string").str.strip()

# Do not silently remove rows from headline calculations: show raw quality and analyze valid positive-sales records.
df["Data Issue"] = np.select(
    [df["Sales"].isna(), df["Gross Profit"].isna(), df["Cost"].isna(), df["Sales"] <= 0, df["Units"].isna() | (df["Units"] <= 0)],
    ["Missing sales", "Missing gross profit", "Missing cost", "Non-positive sales", "Missing/non-positive units"],
    default="Valid"
)
valid = df[(df["Sales"] > 0) & df["Sales"].notna() & df["Gross Profit"].notna() & df["Cost"].notna()].copy()
if valid.empty:
    st.error("No rows with valid positive Sales and non-missing Gross Profit/Cost were found.")
    st.stop()

valid["Gross Margin %"] = np.where(valid["Sales"] != 0, valid["Gross Profit"] / valid["Sales"] * 100, np.nan)
valid["Profit per Unit"] = np.where(valid["Units"] > 0, valid["Gross Profit"] / valid["Units"], np.nan)
total_sales = valid["Sales"].sum()
total_profit = valid["Gross Profit"].sum()
overall_margin = total_profit / total_sales * 100 if total_sales else np.nan

st.sidebar.header("Filters")
filtered = valid.copy()
if "Order Date" in filtered.columns and filtered["Order Date"].notna().any():
    min_date, max_date = filtered["Order Date"].min().date(), filtered["Order Date"].max().date()
    date_range = st.sidebar.date_input("Order date range", value=(min_date, max_date), min_value=min_date, max_value=max_date)
    if isinstance(date_range, tuple) and len(date_range) == 2:
        filtered = filtered[filtered["Order Date"].dt.date.between(date_range[0], date_range[1])]
if "Division" in filtered.columns:
    divisions = sorted(filtered["Division"].dropna().unique().tolist())
    selected_divisions = st.sidebar.multiselect("Division", divisions, default=divisions)
    if selected_divisions:
        filtered = filtered[filtered["Division"].isin(selected_divisions)]
    elif divisions:
        filtered = filtered.iloc[0:0]
threshold = st.sidebar.slider("Low-margin threshold (%)", min_value=-100, max_value=100, value=20, step=1)
search = st.sidebar.text_input("Search product")
if "Product Name" in filtered.columns and search:
    filtered = filtered[filtered["Product Name"].astype(str).str.contains(search, case=False, na=False)]

if filtered.empty:
    st.warning("No rows match these filters. Adjust the filters to continue.")
    st.stop()

sales = filtered["Sales"].sum()
profit = filtered["Gross Profit"].sum()
margin = profit / sales * 100 if sales else np.nan
units = filtered["Units"].sum(min_count=1)
c1, c2, c3, c4 = st.columns(4)
c1.metric("Revenue", f"${sales:,.2f}")
c2.metric("Gross Profit", f"${profit:,.2f}")
c3.metric("Gross Margin", f"{margin:.2f}%")
c4.metric("Units", f"{units:,.0f}" if pd.notna(units) else "N/A")

tab1, tab2, tab3, tab4, tab5 = st.tabs(["Overview", "Product Profitability", "Division Performance", "Cost & Margin Risk", "Data Quality"])

with tab1:
    left, right = st.columns(2)
    if "Order Date" in filtered.columns and filtered["Order Date"].notna().any():
        monthly = filtered.dropna(subset=["Order Date"]).assign(Month=lambda x: x["Order Date"].dt.to_period("M").astype(str)).groupby("Month", as_index=False).agg(Sales=("Sales","sum"), Profit=("Gross Profit","sum"))
        with left:
            st.plotly_chart(px.line(monthly, x="Month", y=["Sales","Profit"], markers=True, title="Monthly Revenue & Gross Profit"), use_container_width=True)
    if "Division" in filtered.columns:
        div = filtered.groupby("Division", as_index=False).agg(Sales=("Sales","sum"), Profit=("Gross Profit","sum"))
        with right:
            st.plotly_chart(px.bar(div, x="Division", y=["Sales","Profit"], barmode="group", title="Revenue vs Gross Profit by Division"), use_container_width=True)
    st.markdown("### Executive snapshot")
    st.write(f"Filtered dataset contains **{len(filtered):,} valid rows**. Weighted gross margin is **{margin:.2f}%**.")
    st.caption("Margin is calculated as total Gross Profit divided by total Sales; this is a weighted margin.")

with tab2:
    product_col = "Product Name" if "Product Name" in filtered.columns else "Product ID" if "Product ID" in filtered.columns else None
    if product_col:
        products = filtered.groupby(product_col, dropna=False, as_index=False).agg(
            Sales=("Sales","sum"), Profit=("Gross Profit","sum"), Cost=("Cost","sum"), Units=("Units","sum"))
        products["Gross Margin %"] = np.where(products["Sales"] != 0, products["Profit"] / products["Sales"] * 100, np.nan)
        products["Profit per Unit"] = np.where(products["Units"] > 0, products["Profit"] / products["Units"], np.nan)
        products["Revenue Contribution %"] = products["Sales"] / products["Sales"].sum() * 100
        products["Profit Contribution %"] = np.where(products["Profit"].sum() != 0, products["Profit"] / products["Profit"].sum() * 100, np.nan)
        st.plotly_chart(px.bar(products.nlargest(15, "Profit").sort_values("Profit"), x="Profit", y=product_col, orientation="h", title="Top 15 Products by Gross Profit"), use_container_width=True)
        st.dataframe(products.sort_values("Profit", ascending=False), use_container_width=True, hide_index=True)
        st.download_button("Download product analysis CSV", products.to_csv(index=False).encode("utf-8"), "product_profitability.csv", "text/csv")
    else:
        st.warning("Add Product Name or Product ID to enable product-level analysis.")

with tab3:
    if "Division" in filtered.columns:
        div = filtered.groupby("Division", dropna=False, as_index=False).agg(Sales=("Sales","sum"), Profit=("Gross Profit","sum"), Cost=("Cost","sum"), Units=("Units","sum"))
        div["Gross Margin %"] = np.where(div["Sales"] != 0, div["Profit"] / div["Sales"] * 100, np.nan)
        a, b = st.columns(2)
        with a:
            st.plotly_chart(px.bar(div, x="Division", y="Gross Margin %", title="Weighted Gross Margin by Division"), use_container_width=True)
        with b:
            st.plotly_chart(px.scatter(div, x="Sales", y="Profit", size="Units", color="Division", title="Division Revenue vs Profit"), use_container_width=True)
        st.dataframe(div.sort_values("Profit", ascending=False), use_container_width=True, hide_index=True)
    else:
        st.warning("Division field not found.")

with tab4:
    filtered["Gross Margin %"] = np.where(filtered["Sales"] != 0, filtered["Gross Profit"] / filtered["Sales"] * 100, np.nan)
    risk = filtered[filtered["Gross Margin %"] < threshold].copy()
    a, b = st.columns(2)
    with a:
        st.plotly_chart(px.scatter(filtered, x="Sales", y="Cost", color="Division" if "Division" in filtered.columns else None, hover_name="Product Name" if "Product Name" in filtered.columns else None, title="Cost vs Sales"), use_container_width=True)
    with b:
        st.plotly_chart(px.histogram(filtered, x="Gross Margin %", nbins=30, title="Gross Margin Distribution"), use_container_width=True)
    st.write(f"**Margin-risk rows:** {len(risk):,} (margin below {threshold}%).")
    st.dataframe(risk, use_container_width=True, hide_index=True)
    st.download_button("Download margin-risk rows", risk.to_csv(index=False).encode("utf-8"), "margin_risk.csv", "text/csv")

with tab5:
    quality = df["Data Issue"].value_counts(dropna=False).rename_axis("Issue").reset_index(name="Rows")
    st.dataframe(quality, use_container_width=True, hide_index=True)
    st.write(f"Raw rows: **{len(df):,}** • Rows used for profitability: **{len(valid):,}**")
    st.caption("Review excluded rows before final reporting. A negative gross profit may be a genuine loss and should not automatically be removed.")
    st.dataframe(df.head(100), use_container_width=True, hide_index=True)
