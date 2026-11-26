import mysql.connector
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Job Trend Analysis", layout="wide")

st.title("Data Job Trend Analysis")
st.caption("Synthetic dataset · August to October 2026")

password = st.sidebar.text_input("MySQL password", type="password")

if not password:
    st.info("Enter your MySQL password in the sidebar to load the dashboard.")
    st.stop()

try:
    with mysql.connector.connect(
        host="localhost",
        user="root",
        password=password,
        database="job_trends"
    ) as db:
        with db.cursor(dictionary=True) as cursor:
            cursor.execute(
                "SELECT role, posted_date, min_exp, skills FROM jobs"
            )
            df = pd.DataFrame(cursor.fetchall())
except mysql.connector.Error as error:
    st.error(f"MySQL error: {error}")
    st.stop()

if df.empty:
    st.info("The jobs table is empty. Run job_data.sql first.")
    st.stop()

df["month"] = pd.to_datetime(df["posted_date"]).dt.strftime("%Y-%m")
months = sorted(df["month"].unique())

roles = sorted(df["role"].unique())
selected_roles = st.sidebar.multiselect("Job roles", roles, default=roles)
fresher_only = st.sidebar.checkbox("Show only fresher listings")

jobs = df[df["role"].isin(selected_roles)]
fresh = jobs[jobs["min_exp"] == 0]

if fresher_only:
    jobs = fresh

if jobs.empty:
    st.info("No listings match the selected filters.")
    st.stop()

col1, col2 = st.columns(2)
col1.metric("Listings shown", len(jobs))
col2.metric("Fresher listings", len(fresh))

st.subheader("Monthly listings by role")
trend = jobs.groupby(["month", "role"]).size().unstack(fill_value=0)
trend = trend.reindex(months, fill_value=0)
st.line_chart(trend)

left, right = st.columns(2)

with left:
    st.subheader("Fresher openings by role")
    if fresh.empty:
        st.info("No fresher listings for the selected roles.")
    else:
        st.bar_chart(fresh["role"].value_counts())

with right:
    st.subheader("Top skills in fresher listings")
    if fresh.empty:
        st.info("No fresher skills to display.")
    else:
        skills = fresh["skills"].str.split(",").explode().str.strip()
        st.bar_chart(skills.value_counts().head(5))

with st.expander("View job listings"):
    st.dataframe(jobs.drop(columns="month"), hide_index=True)