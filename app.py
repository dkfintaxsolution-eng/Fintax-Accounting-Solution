from datetime import date
# Compact period filter - Top Right

today = date.today()

left_space, right_filter = st.columns([5, 1])

with right_filter:
    filter_type = st.selectbox(
        "📅 Period",
        ["Monthly", "Quarterly", "Yearly"],
        label_visibility="collapsed"
    )

    if filter_type == "Monthly":
        selected_month = st.selectbox(
            "Month",
            list(range(1, 13)),
            index=today.month - 1,
            format_func=lambda x: date(2000, x, 1).strftime("%b")
        )
        selected_year = st.selectbox(
            "Year",
            list(range(2020, 2036)),
            index=today.year - 2020
        )

    elif filter_type == "Quarterly":
        selected_quarter = st.selectbox(
            "Quarter",
            ["Q1 (Apr-Jun)", "Q2 (Jul-Sep)",
             "Q3 (Oct-Dec)", "Q4 (Jan-Mar)"]
        )
        selected_year = st.selectbox(
            "Financial Year",
            list(range(2020, 2036)),
            index=today.year - 2020
        )

    else:
        selected_year = st.selectbox(
            "Financial Year",
            list(range(2020, 2036)),
            index=today.year - 2020
        )
