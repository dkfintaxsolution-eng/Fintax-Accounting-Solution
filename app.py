
import streamlit as st
from datetime import date

# ==================================
# PAGE SETTINGS
# ==================================

st.set_page_config(
    page_title="DK Fintax Accounting",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================
# COMPACT CSS DESIGN
# ==================================

st.markdown("""
<style>

.block-container {
    padding-top: 1rem;
    padding-bottom: 0rem;
    padding-left: 2rem;
    padding-right: 2rem;
}

h1 {
    font-size: 27px !important;
    padding-bottom: 0px !important;
}

h2 {
    font-size: 21px !important;
}

h3 {
    font-size: 16px !important;
}

div[data-testid="stMetric"] {
    background: rgba(128,128,128,0.08);
    padding: 12px;
    border-radius: 10px;
    border: 1px solid rgba(128,128,128,0.2);
}

div[data-testid="stMetricValue"] {
    font-size: 23px;
}

div[data-testid="stMetricLabel"] {
    font-size: 13px;
}

div[data-testid="stVerticalBlock"] {
    gap: 0.6rem;
}

hr {
    margin-top: 0.4rem;
    margin-bottom: 0.4rem;
}

</style>
""", unsafe_allow_html=True)

# ==================================
# HEADER
# ==================================

header_left, header_right = st.columns([4, 1])

with header_left:
    st.title("🏢 DK Fintax Solution")
    st.caption("Accounting & Financial Management System")

with header_right:
    st.write("")
    st.write("")
    period = st.selectbox(
        "📅 Financial Period",
        ["Monthly", "Quarterly", "Yearly"]
    )

# ==================================
# PERIOD FILTER
# ==================================

today = date.today()

if period == "Monthly":

    p1, p2, space = st.columns([1, 1, 4])

    with p1:
        month = st.selectbox(
            "Month",
            range(1, 13),
            index=today.month - 1,
            format_func=lambda x: date(2000, x, 1).strftime("%b")
        )

    with p2:
        year = st.selectbox(
            "Year",
            range(2020, 2036),
            index=min(today.year - 2020, 15)
        )

elif period == "Quarterly":

    p1, p2, space = st.columns([1, 1, 4])

    with p1:
        quarter = st.selectbox(
            "Quarter",
            ["Q1 Apr-Jun", "Q2 Jul-Sep",
             "Q3 Oct-Dec", "Q4 Jan-Mar"]
        )

    with p2:
        year = st.selectbox(
            "Financial Year",
            range(2020, 2036),
            index=min(today.year - 2020, 15)
        )

else:

    p1, space = st.columns([1, 5])

    with p1:
        year = st.selectbox(
            "Financial Year",
            range(2020, 2036),
            index=min(today.year - 2020, 15)
        )

# ==================================
# SIDEBAR
# ==================================

st.sidebar.title("📋 DK FINTAX")

menu = st.sidebar.radio(
    "MAIN MENU",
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

# ==================================
# DASHBOARD
# ==================================

if menu == "Dashboard":

    st.subheader("📊 Financial Dashboard")

    # FIRST ROW
    c1, c2, c3 = st.columns(3)

    c1.metric("💰 Total Sales", "₹0.00")
    c2.metric("🛒 Total Purchase", "₹0.00")
    c3.metric("💸 Total Expenses", "₹0.00")

    # SECOND ROW
    c4, c5, c6 = st.columns(3)

    c4.metric("📈 Net Profit", "₹0.00")
    c5.metric("🧾 GST Payable", "₹0.00")
    c6.metric("👥 Receivables", "₹0.00")

    st.divider()

    # BUSINESS OVERVIEW
    st.subheader("📌 Business Overview")

    left, right = st.columns(2)

    with left:
        st.info("💰 Sales & Purchase Summary")
        st.write("Total Sales: ₹0.00")
        st.write("Total Purchase: ₹0.00")

    with right:
        st.info("💳 Payment Summary")
        st.write("Customer Receivables: ₹0.00")
        st.write("GST Payable: ₹0.00")

    st.caption("© DK Fintax Solution | Accounting Management System")

# ==================================
# OTHER MODULES
# ==================================

elif menu == "Sales":
    st.subheader("💰 Sales Management")
    st.info("Sales module coming soon.")

elif menu == "Purchase":
    st.subheader("🛒 Purchase Management")
    st.info("Purchase module coming soon.")

elif menu == "Expenses":
    st.subheader("💸 Expense Management")
    st.info("Expense module coming soon.")

elif menu == "Customers":
    st.subheader("👥 Customer Management")
    st.info("Customer module coming soon.")

elif menu == "Suppliers":
    st.subheader("🏭 Supplier Management")
    st.info("Supplier module coming soon.")

elif menu == "Inventory":
    st.subheader("📦 Inventory Management")
    st.info("Inventory module coming soon.")

elif menu == "Banking":
    st.subheader("🏦 Banking Management")
    st.info("Banking module coming soon.")

elif menu == "GST":
    st.subheader("🧾 GST Management")
    st.info("GST module coming soon.")

elif menu == "Reports":
    st.subheader("📊 Financial Reports")
    st.info("Reports module coming soon.")
