
import streamlit as st
from datetime import date

# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="DK Fintax Accounting",
    page_icon="📊",
    layout="wide"
)

# =====================================
# HEADER
# =====================================

st.title("🏢 DK Fintax Solution")
st.caption("Accounting & Financial Management System")

st.divider()

# =====================================
# SIDEBAR MENU
# =====================================

st.sidebar.title("📋 MAIN MENU")

menu = st.sidebar.radio(
    "Select Module",
    [
        "Dashboard",
        "Sales",
        "Purchase",
        "Expenses",
        "Customers",
        "Suppliers",
        "Inventory",
        "Banking",
        "GST",
        "Reports"
    ]
)

# =====================================
# DASHBOARD
# =====================================

if menu == "Dashboard":

    # Header and filter on right
    left, right = st.columns([5, 1])

    with left:
        st.header("📊 Financial Dashboard")

    today = date.today()

    with right:

        filter_type = st.selectbox(
            "📅 Period",
            ["Monthly", "Quarterly", "Yearly"],
            key="period_filter"
        )

        if filter_type == "Monthly":

            selected_month = st.selectbox(
                "Month",
                range(1, 13),
                index=today.month - 1,
                format_func=lambda x: date(
                    2000, x, 1
                ).strftime("%b"),
                key="month_filter"
            )

            selected_year = st.selectbox(
                "Year",
                range(2020, 2036),
                index=today.year - 2020,
                key="month_year"
            )

        elif filter_type == "Quarterly":

            selected_quarter = st.selectbox(
                "Quarter",
                [
                    "Q1 (Apr-Jun)",
                    "Q2 (Jul-Sep)",
                    "Q3 (Oct-Dec)",
                    "Q4 (Jan-Mar)"
                ],
                key="quarter_filter"
            )

            selected_year = st.selectbox(
                "Financial Year",
                range(2020, 2036),
                index=min(today.year - 2020, 15),
                key="quarter_year"
            )

        else:

            selected_year = st.selectbox(
                "Financial Year",
                range(2020, 2036),
                index=min(today.year - 2020, 15),
                key="annual_year"
            )

    st.divider()

    # =================================
    # FINANCIAL SUMMARY
    # =================================

    st.subheader("💼 Financial Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "💰 Total Sales",
        "₹0.00"
    )

    col2.metric(
        "🛒 Total Purchase",
        "₹0.00"
    )

    col3.metric(
        "💸 Total Expenses",
        "₹0.00"
    )

    col4, col5, col6 = st.columns(3)

    col4.metric(
        "📈 Net Profit",
        "₹0.00"
    )

    col5.metric(
        "🧾 GST Payable",
        "₹0.00"
    )

    col6.metric(
        "👥 Receivables",
        "₹0.00"
    )

    st.divider()

    # =================================
    # BUSINESS OVERVIEW
    # =================================

    st.subheader("📊 Business Overview")

    left_box, right_box = st.columns(2)

    with left_box:

        st.info("💰 Sales & Purchase Summary")

        st.write("Total Sales: ₹0.00")
        st.write("Total Purchase: ₹0.00")

    with right_box:

        st.info("💳 Payment Summary")

        st.write("Customer Receivables: ₹0.00")
        st.write("GST Payable: ₹0.00")

    st.divider()

    st.success(
        "Welcome to DK Fintax Accounting Software!"
    )

# =====================================
# SALES MODULE
# =====================================

elif menu == "Sales":

    st.header("💰 Sales Management")
    st.info("Sales invoice module coming soon.")

# =====================================
# PURCHASE MODULE
# =====================================

elif menu == "Purchase":

    st.header("🛒 Purchase Management")
    st.info("Purchase entry module coming soon.")

# =====================================
# EXPENSE MODULE
# =====================================

elif menu == "Expenses":

    st.header("💸 Expense Management")
    st.info("Expense entry module coming soon.")

# =====================================
# CUSTOMER MODULE
# =====================================

elif menu == "Customers":

    st.header("👥 Customer Management")
    st.info("Customer master module coming soon.")

# =====================================
# SUPPLIER MODULE
# =====================================

elif menu == "Suppliers":

    st.header("🏭 Supplier Management")
    st.info("Supplier master module coming soon.")

# =====================================
# INVENTORY MODULE
# =====================================

elif menu == "Inventory":

    st.header("📦 Inventory Management")
    st.info("Inventory module coming soon.")

# =====================================
# BANKING MODULE
# =====================================

elif menu == "Banking":

    st.header("🏦 Banking Management")
    st.info("Banking module coming soon.")

# =====================================
# GST MODULE
# =====================================

elif menu == "GST":

    st.header("🧾 GST Management")
    st.info("GST module coming soon.")

# =====================================
# REPORTS MODULE
# =====================================

elif menu == "Reports":

    st.header("📊 Financial Reports")
    st.info("Financial reporting module coming soon.")
