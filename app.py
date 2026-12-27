
import streamlit as st

st.set_page_config(
    page_title="DK Fintax Accounting",
    page_icon="📊",
    layout="wide"
)

# Application Header
st.title("🏢 DK Fintax Solution")
st.subheader("Accounting & Financial Management System")
st.divider()

# Sidebar Menu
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

# Dashboard
if menu == "Dashboard":

    st.header("📊 Financial Dashboard")

    st.caption("Overview of your business finances")

    # First Row
    col1, col2, col3 = st.columns(3)

    col1.metric("💰 Total Sales", "₹0.00")
    col2.metric("🛒 Total Purchase", "₹0.00")
    col3.metric("💸 Total Expenses", "₹0.00")

    # Second Row
    col4, col5, col6 = st.columns(3)

    col4.metric("📈 Net Profit", "₹0.00")
    col5.metric("🧾 GST Payable", "₹0.00")
    col6.metric("👥 Receivables", "₹0.00")

    st.divider()

    st.subheader("Business Overview")

    left, right = st.columns(2)

    with left:
        st.info("Sales and Purchase Summary")
        st.write("Total Sales: ₹0.00")
        st.write("Total Purchase: ₹0.00")

    with right:
        st.info("Payment Summary")
        st.write("Customer Receivables: ₹0.00")
        st.write("GST Payable: ₹0.00")

    st.success("Welcome to DK Fintax Accounting Software!")

# Other Modules
elif menu == "Sales":
    st.header("Sales Management")
    st.info("Sales invoice module will be developed next.")

elif menu == "Purchase":
    st.header("Purchase Management")
    st.info("Purchase entry module will be developed next.")

elif menu == "Expenses":
    st.header("Expense Management")
    st.info("Expense entry module will be developed next.")

elif menu == "Customers":
    st.header("Customer Management")
    st.info("Customer master module will be developed next.")

elif menu == "Reports":
    st.header("Financial Reports")
    st.info("Financial reporting module will be developed next.")
