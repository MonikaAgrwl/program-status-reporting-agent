import streamlit as st
from report_generator import (
    generate_report,
    calculate_rag,
    calculate_metrics
)
import pandas as pd

st.set_page_config(page_title="Program Status Reporting Agent")

st.title("📊 Program Status Reporting Agent")

updates = st.text_area(
    "Paste Program Updates",
    height=300
)

if st.button("Generate Report"):

    rag_status = calculate_rag(updates)
    metrics = calculate_metrics(updates)

    if rag_status == "GREEN":
        status_display = "🟢 Green"
    elif rag_status == "AMBER":
        status_display = "🟡 Amber"
    else:
        status_display = "🔴 Red"

    with st.spinner("Generating report..."):
        report = generate_report(updates)
    
    dashboard_df = pd.DataFrame(
        {
            "Metric": [
                "Overall Program",
                "Risks",
                "Issues",
                "Accomplishments"
            ],
            "Status": [
                status_display,
                metrics["risks"],
                metrics["issues"],
                metrics["completed"]
            ]
        }
    )

    report_df = pd.DataFrame(
        {
            "Section": ["Executive Summary"],
            "Content": [report]
        }
    )

    st.subheader("Program Dashboard")
    st.table(dashboard_df)

    st.markdown(report)

    excel_file = "program_status_report.xlsx"

    with pd.ExcelWriter(excel_file, engine="openpyxl") as writer:

        dashboard_df.to_excel(
            writer,
            sheet_name="Dashboard",
            index=False
        )

        report_df.to_excel(
            writer,
            sheet_name="Executive Report",
            index=False
        )

    with open(excel_file, "rb") as file:

        st.download_button(
            label="📥 Download Excel Report",
            data=file,
            file_name="program_status_report.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
    