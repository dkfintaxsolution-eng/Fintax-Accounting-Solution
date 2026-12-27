import streamlit as st

st.set_page_config(
    page_title="Fintax Accounting Solution",
    page_icon="📊",
    layout="wide"
)

st.title("DK Fintax Solution")
st.subheader("Online Accounting Application")

st.sidebar.title("Menu")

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

st.header(menu)

if menu == "Dashboard":
    st.success("Welcome to your Accounting Software")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Sales", "₹0")
    col2.metric("Total Expenses", "₹0")
    col3.metric("Net Profit", "₹0")

else:
    st.info(f"{menu} module is ready for development.")
