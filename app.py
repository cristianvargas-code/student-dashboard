import streamlit as st
import pandas as pd

st.title("University Dashboard")

# Load dataset
df = pd.read_csv("university_student_data.csv")

# Convert column names to lowercase (VERY IMPORTANT)
df.columns = df.columns.str.lower()

# Show columns (for verification, puedes quitarlo después)
st.write("Columns in dataset:", df.columns)

# Filters
year = st.selectbox("Select Year", df["year"].unique())
department = st.selectbox("Select Department", df["department"].unique())

# Filter data
filtered_df = df[(df["year"] == year) & (df["department"] == department)]

# Retention Trend
st.subheader("Retention Rate Over Time")
retention = filtered_df.groupby("year")["retention_rate"].mean()
st.line_chart(retention)

# Satisfaction
st.subheader("Satisfaction Score")
st.bar_chart(filtered_df["satisfaction_score"])

# Term Comparison
st.subheader("Term Comparison")
term_data = filtered_df.groupby("term")["retention_rate"].mean()
st.bar_chart(term_data)
