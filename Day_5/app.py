import streamlit as st
from pathlib import Path

st.set_page_config(page_title="Employee Dashboard")

st.title("Employee Salary Analysis Dashboard")

figures = Path(__file__).parent / "reports" / "figures"

st.subheader("Average Salary by Department")
st.image(str(figures / "01_bar_chart.png"))

st.subheader("Employee Salary Distribution")
st.image(str(figures / "02_histogram.png"))