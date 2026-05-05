import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.title("University Dashboard")

df = pd.read_csv("university_student_data.csv")

# Filters
year = st.selectbox("Select Year", df["year"].unique())
department = st.selectbox("Select Department", df["department"].unique())

filtered_df = df[(df["year"] == year) & (df["department"] == department)]

st.subheader("Retention Rate Over Time")
retention = filtered_df.groupby("year")["retention_rate"].mean()
st.line_chart(retention)

st.subheader("Satisfaction Score")
st.bar_chart(filtered_df["satisfaction_score"])

st.subheader("Term Comparison")
term_data = filtered_df.groupby("term")["retention_rate"].mean()
st.bar_chart(term_data)