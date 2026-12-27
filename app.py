
import streamlit as st
from datetime import date

st.set_page_config(
    page_title="DK Fintax Accounting",
    page_icon="📊",
    layout="wide"
)

# ---------------- PAGE DESIGN ----------------

st.title("🏢 DK Fintax Solution")
st.caption("Accounting & Financial Management System")
st.divider()

# ---------------- SIDEBAR ----------------

st.sidebar.title("📋 Main Menu")

menu = st.sidebar.radio(
    "Select Module",
    [
        "Dashboard",
        "Sales",
        "Purchase",
        "Expenses",
        "Customers",
        "Reports"
    ]
)

# ---------------- DASHBOARD ----------------

if menu == "Dashboard":

    st.header("📊 Financial Dashboard")

    # Date filters
    st.subheader("📅 Financial Period Filter")

    filter_type = st.selectbox(
        "Select Period",
        ["Monthly", "Quarterly", "Yearly"]
    )

    today = date.today()

    if filter_type == "Monthly":
        selected_month = st.selectbox(
            "Select Month",
            list(range(1, 13)),
            index=today.month - 1,
            format_func=lambda x: date(2000, x, 1).strftime("%B")
        )
        selected_year = st.selectbox(
            "Select Year",
            list(range(2020, 2036)),
            index=today.year - 2020
        )
        st.info(f"Showing: {date(selected_year, selected_month, 1).strftime('%B %Y')}")

    elif filter_type == "Quarterly":
        selected_quarter = st.selectbox(
            "Select Quarter",
            ["Q1 (Apr-Jun)", "Q2 (Jul-Sep)", "Q3 (Oct-Dec)", "Q4 (Jan-Mar)"]
        )
        selected_year = st.selectbox(
            "Select Financial Year",
            list(range(2020, 2036)),
            index=today.year - 2020
        )
        st.info(f"Showing: {selected_quarter}, FY {selected_year}-{selected_year+1}")

    else:
        selected_year = st.selectbox(
            "Select Financial Year",
            list(range(2020, 2036)),
            index=today.year - 2020
        )
        st.info(f"Showing: FY {selected_year}-{selected_year+1}")

    st.divider()

    # Financial summary cards
    st.subheader("💼 Financial Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric("💰 Total Sales", "₹0.00")
    col2.metric("🛒 Total Purchase", "₹0.00")
    col3.metric("💸 Total Expenses", "₹0.00")

    col4, col5, col6 = st.columns(3)

    col4.metric("📈 Net Profit", "₹0.00")
    col5.metric("🧾 GST Payable", "₹0.00")
    col6.metric("👥 Receivables", "₹0.00")

    st.divider()

    # Business overview
    st.subheader("📊 Business Overview")

    left, right = st.columns(2)

    with left:
        st.info("💵 Sales & Purchase")
        st.write("💰 Total Sales: ₹0.00")
        st.write("🛒 Total Purchase: ₹0.00")

    with right:
        st.info("💳 Payment Summary")
        st.write("👥 Customer Receivables: ₹0.00")
        st.write("🧾 GST Payable: ₹0.00")

    st.success("Welcome to DK Fintax Accounting Software!")

# ---------------- OTHER MODULES ----------------

elif menu == "Sales":
    st.header("💰 Sales Management")
    st.info("Sales invoice module will be developed next.")

elif menu == "Purchase":
    st.header("🛒 Purchase Management")
    st.info("Purchase entry module will be developed next.")

elif menu == "Expenses":
    st.header("💸 Expense Management")
    st.info("Expense entry module will be developed next.")

elif menu == "Customers":
    st.header("👥 Customer Management")
    st.info("Customer master module will be developed next.")

elif menu == "Reports":
    st.header("📊 Financial Reports")
    st.info("Financial reporting module will be developed next.")
