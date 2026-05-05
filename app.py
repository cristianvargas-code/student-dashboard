import streamlit as st
import pandas as pd

st.title("University Dashboard")

# Load dataset
df = pd.read_csv("university_student_data.csv")


# FILTER
term = st.selectbox("Select Term", df["Term"].unique())

filtered_df = df[df["Term"] == term]


# KPIs
st.subheader("Key Metrics")

st.write("Total Enrolled:", int(filtered_df["Enrolled"].sum()))
st.write("Average Retention Rate:", round(filtered_df["Retention Rate (%)"].mean(), 2))
st.write("Average Satisfaction:", round(filtered_df["Student Satisfaction (%)"].mean(), 2))


# RETENTION OVER TIME
st.subheader("Retention Rate Over Time")

retention = filtered_df.groupby("Year")["Retention Rate (%)"].mean()
st.line_chart(retention)


# SATISFACTION BY YEAR
st.subheader("Satisfaction by Year")

satisfaction = filtered_df.groupby("Year")["Student Satisfaction (%)"].mean()
st.bar_chart(satisfaction)


# SPRING VS FALL (TERM)
st.subheader("Retention by Term")

term_data = df.groupby("Term")["Retention Rate (%)"].mean()
st.bar_chart(term_data)


# ENROLLMENT BY DEPARTMENT
st.subheader("Enrollment by Department")

dept_data = filtered_df[[
    "Engineering Enrolled",
    "Business Enrolled",
    "Arts Enrolled",
    "Science Enrolled"
]].sum()

st.bar_chart(dept_data)
