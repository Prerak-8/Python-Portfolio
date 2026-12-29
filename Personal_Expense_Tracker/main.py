import csv
import io
import json
from datetime import date
from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

try:
    import plotly.express as px

    HAS_PLOTLY = True
except ImportError:
    HAS_PLOTLY = False

DATA_FILE = Path("Personal_Expense_Tracker.json")
CSV_FILE = "Personal_Expense_Tracker.csv"
CATEGORIES = ["Travel", "Food", "Rent", "Shopping", "Health", "Fitness", "Bills"]


def load_data():
    """Load saved tracker data, or create an empty tracker."""
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, dict):
            raise ValueError("Invalid tracker data")

        data.setdefault("salary", 0.0)
        data.setdefault("expenses", [])
        return data

    except (FileNotFoundError, json.JSONDecodeError, ValueError):
        return {"salary": 0.0, "expenses": []}


def save_data():
    """Save the current tracker data to the JSON file."""
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(st.session_state.tracker_data, file, indent=4)


def expenses_to_df(expenses):
    """Normalize expenses into a clean DataFrame."""
    if not expenses:
        return pd.DataFrame(columns=["date", "category", "description", "amount spent"])

    df = pd.DataFrame(expenses).copy()
    for col in ["date", "category", "description", "amount spent"]:
        if col not in df.columns:
            df[col] = 0.0 if col == "amount spent" else ""
    df["amount spent"] = pd.to_numeric(df["amount spent"], errors="coerce").fillna(0.0)
    df["date_dt"] = pd.to_datetime(df["date"], errors="coerce")
    df["description"] = df["description"].fillna("").astype(str)
    df["category"] = df["category"].fillna("Other").astype(str)
    return df


def df_to_csv_bytes(df):
    """Convert a DataFrame to UTF-8 CSV bytes."""
    export_cols = [c for c in ["date", "category", "description", "amount spent"] if c in df.columns]
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=export_cols)
    writer.writeheader()
    for row in df[export_cols].to_dict(orient="records"):
        writer.writerow(row)
    return output.getvalue().encode("utf-8")


st.set_page_config(
    page_title="Personal Expense Tracker",
    page_icon="💰",
    layout="wide",
)

if "tracker_data" not in st.session_state:
    st.session_state.tracker_data = load_data()

data = st.session_state.tracker_data
df = expenses_to_df(data["expenses"])

st.title("💰 Personal Expense Tracker")
st.caption("Manage your salary, record expenses, visualize trends, and export reports.")
st.divider()

# Overview metrics
salary_value = float(data["salary"])
spent_value = float(df["amount spent"].sum()) if not df.empty else 0.0
balance_value = salary_value - spent_value
spent_pct = (spent_value / salary_value * 100) if salary_value > 0 else 0.0

col1, col2, col3, col4 = st.columns(4)
col1.metric("Salary", f"₹{salary_value:,.2f}")
col2.metric("Total expenses", f"₹{spent_value:,.2f}")
col3.metric("Remaining balance", f"₹{balance_value:,.2f}")
col4.metric("Budget used", f"{spent_pct:.1f}%")

if salary_value > 0:
    st.progress(min(max(spent_pct / 100.0, 0.0), 1.0))
    if balance_value < 0:
        st.warning(f"You are over budget by ₹{abs(balance_value):,.2f}.")

st.divider()

# Sidebar: quick CSV / JSON downloads & import
with st.sidebar:
    st.header("Quick Export & Import")
    if not df.empty:
        st.download_button(
            "⬇️ Download Expenses CSV",
            data=df_to_csv_bytes(df),
            file_name=CSV_FILE,
            mime="text/csv",
            use_container_width=True,
        )
    st.download_button(
        "⬇️ Download JSON Backup",
        data=json.dumps(data, indent=4).encode("utf-8"),
        file_name="Personal_Expense_Tracker_backup.json",
        mime="application/json",
        use_container_width=True,
    )

    uploaded_csv = st.file_uploader("Import CSV expenses", type=["csv"])
    if uploaded_csv is not None and st.button("Merge CSV rows", use_container_width=True):
        imported = pd.read_csv(uploaded_csv)
        added = 0
        for _, r in imported.iterrows():
            amt = pd.to_numeric(r.get("amount spent", 0), errors="coerce")
            if pd.notna(amt) and float(amt) > 0:
                data["expenses"].append(
                    {
                        "date": str(r.get("date", date.today())),
                        "category": str(r.get("category", "Bills")),
                        "description": "" if pd.isna(r.get("description")) else str(r.get("description")),
                        "amount spent": float(amt),
                    }
                )
                added += 1
        save_data()
        st.success(f"Imported {added} row(s).")
        st.rerun()

tab_salary, tab_expenses, tab_charts, tab_search, tab_delete, tab_export = st.tabs(
    ["Salary", "Add expenses", "Charts", "Search", "Delete", "Export & CSV"]
)

# 1. Salary
with tab_salary:
    st.subheader("Add or update salary")
    salary_action = st.radio(
        "Choose an action",
        ["Add salary", "Update salary"],
        horizontal=True,
        key="salary_action",
    )
    with st.form("salary_form"):
        default_val = 0.0 if salary_action == "Add salary" else float(data["salary"])
        new_salary = st.number_input("Enter amount (₹)", min_value=0.0, value=default_val, step=100.0)
        salary_submit = st.form_submit_button("Save salary", use_container_width=True)

    if salary_submit:
        data["salary"] = float(data["salary"]) + new_salary if salary_action == "Add salary" else new_salary
        save_data()
        st.success(f"Salary saved: ₹{float(data['salary']):,.2f}")
        st.rerun()

# 2. Add Expenses
with tab_expenses:
    st.subheader("Record a new expense")
    with st.form("expense_form", clear_on_submit=True):
        c1, c2 = st.columns(2)
        with c1:
            category = st.selectbox("Category", CATEGORIES)
            amount = st.number_input("Amount spent (₹)", min_value=0.01, step=10.0)
        with c2:
            exp_date = st.date_input("Date", value=date.today())
            description = st.text_input("Description (optional)", placeholder="e.g., Lunch, Metro pass")
        expense_submit = st.form_submit_button("Add expense", use_container_width=True)

    if expense_submit:
        data["expenses"].append(
            {
                "date": str(exp_date),
                "category": category,
                "description": description.strip(),
                "amount spent": float(amount),
            }
        )
        save_data()
        st.success(f"Added ₹{amount:,.2f} under **{category}**.")
        st.rerun()

# 3. Charts
with tab_charts:
    st.subheader("Expense Charts & Analytics")
    if df.empty:
        st.info("Add some expenses first to generate charts.")
    else:
        cat_summary = (
            df.groupby("category", as_index=False)["amount spent"]
            .sum()
            .sort_values("amount spent", ascending=False)
        )
        daily_summary = (
            df.dropna(subset=["date_dt"])
            .groupby("date_dt", as_index=False)["amount spent"]
            .sum()
            .sort_values("date_dt")
        )
        daily_summary["cumulative"] = daily_summary["amount spent"].cumsum()

        r1c1, r1c2 = st.columns(2)
        with r1c1:
            st.markdown("**Spending by Category (Bar)**")
            st.bar_chart(cat_summary.set_index("category")["amount spent"])

        with r1c2:
            st.markdown("**Category Share (Pie / Donut)**")
            if HAS_PLOTLY:
                fig_pie = px.pie(cat_summary, names="category", values="amount spent", hole=0.45)
                st.plotly_chart(fig_pie, use_container_width=True)
            else:
                donut = (
                    alt.Chart(cat_summary)
                    .mark_arc(innerRadius=55)
                    .encode(theta="amount spent:Q", color="category:N", tooltip=["category", "amount spent"])
                )
                st.altair_chart(donut, use_container_width=True)

        r2c1, r2c2 = st.columns(2)
        with r2c1:
            st.markdown("**Daily Spending Trend (Line)**")
            if not daily_summary.empty:
                st.line_chart(daily_summary.set_index("date_dt")["amount spent"])

        with r2c2:
            st.markdown("**Cumulative Spend Over Time (Area)**")
            if not daily_summary.empty:
                st.area_chart(daily_summary.set_index("date_dt")["cumulative"])

        r3c1, r3c2 = st.columns(2)
        with r3c1:
            st.markdown("**Horizontal Category Ranking**")
            hbar = (
                alt.Chart(cat_summary)
                .mark_bar()
                .encode(
                    y=alt.Y("category:N", sort="-x", title="Category"),
                    x=alt.X("amount spent:Q", title="Total (₹)"),
                    tooltip=["category", "amount spent"],
                )
            )
            st.altair_chart(hbar, use_container_width=True)

        with r3c2:
            st.markdown("**Individual Transactions (Scatter)**")
            scatter_df = df.dropna(subset=["date_dt"])
            if not scatter_df.empty:
                scatter = (
                    alt.Chart(scatter_df)
                    .mark_circle(size=90)
                    .encode(
                        x=alt.X("date_dt:T", title="Date"),
                        y=alt.Y("amount spent:Q", title="Amount (₹)"),
                        color="category:N",
                        tooltip=["date", "category", "description", "amount spent"],
                    )
                )
                st.altair_chart(scatter, use_container_width=True)

        if HAS_PLOTLY and not df.dropna(subset=["date_dt"]).empty:
            st.markdown("**Category Treemap**")
            treemap_df = df.copy()
            treemap_df["label"] = treemap_df.apply(
                lambda r: r["description"] if r["description"] else r["category"], axis=1
            )
            fig_tree = px.treemap(treemap_df, path=["category", "label"], values="amount spent")
            st.plotly_chart(fig_tree, use_container_width=True)

# 4. Search
with tab_search:
    st.subheader("Search & filter expenses")
    if df.empty:
        st.info("No expenses recorded yet.")
    else:
        s1, s2, s3 = st.columns(3)
        with s1:
            selected_categories = st.multiselect("Categories", CATEGORIES, default=CATEGORIES)
        with s2:
            keyword = st.text_input("Keyword in description").strip().lower()
        with s3:
            min_amt = st.number_input("Min amount (₹)", min_value=0.0, value=0.0, step=50.0)

        filtered = df[
            df["category"].isin(selected_categories)
            & (df["amount spent"] >= min_amt)
            & (df["description"].str.lower().str.contains(keyword, na=False) if keyword else True)
        ]

        if not filtered.empty:
            st.caption(f"{len(filtered)} match(es) — Total: **₹{filtered['amount spent'].sum():,.2f}**")
            st.dataframe(filtered[["date", "category", "description", "amount spent"]], use_container_width=True, hide_index=True)
            st.download_button(
                "Download filtered CSV",
                data=df_to_csv_bytes(filtered),
                file_name="filtered_expenses.csv",
                mime="text/csv",
            )
        else:
            st.warning("No matching expenses.")

# 5. Delete
with tab_delete:
    st.subheader("Delete expenses")
    if not data["expenses"]:
        st.info("No expenses to delete.")
    else:
        options = {
            f"{i + 1}. [{e.get('date', 'N/A')}] {e.get('category')} — ₹{float(e.get('amount spent', 0)):,.2f}"
            + (f" ({e.get('description')})" if e.get("description") else ""): i
            for i, e in enumerate(data["expenses"])
        }
        selected_label = st.selectbox("Select an expense", list(options.keys()))
        d1, d2 = st.columns(2)
        with d1:
            if st.button("Delete selected", type="primary", use_container_width=True):
                removed = data["expenses"].pop(options[selected_label])
                save_data()
                st.success(f"Deleted ₹{float(removed.get('amount spent', 0)):,.2f}.")
                st.rerun()
        with d2:
            if st.button("Clear all expenses", use_container_width=True):
                data["expenses"] = []
                save_data()
                st.success("Cleared all expenses.")
                st.rerun()

# 6. Export & CSV
with tab_export:
    st.subheader("Export CSV & Summary Reports")
    if df.empty:
        st.info("Add at least one expense before exporting.")
    else:
        st.dataframe(df[["date", "category", "description", "amount spent"]], use_container_width=True, hide_index=True)
        e1, e2 = st.columns(2)
        with e1:
            st.download_button(
                "Download Full Expenses CSV",
                data=df_to_csv_bytes(df),
                file_name=CSV_FILE,
                mime="text/csv",
                use_container_width=True,
            )
        with e2:
            cat_summary = df.groupby("category", as_index=False)["amount spent"].sum()
            st.download_button(
                "Download Category Summary CSV",
                data=cat_summary.to_csv(index=False).encode("utf-8"),
                file_name="Category_Summary.csv",
                mime="text/csv",
                use_container_width=True,
            )
