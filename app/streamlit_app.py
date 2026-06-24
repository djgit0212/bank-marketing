from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "bank-full.csv"


@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH, sep=";")


df = load_data()

st.set_page_config(
    page_title="Bank Marketing Campaign Dashboard",
    page_icon="",
    layout="wide",
)

st.title("Bank Marketing Campaign Dashboard")
st.caption("UCI Bank Marketing dataset | Agile Data Science PMA")

job_options = ["All"] + sorted(df["job"].unique().tolist())
education_options = ["All"] + sorted(df["education"].unique().tolist())

left, right = st.columns(2)
with left:
    selected_job = st.selectbox("Job type", job_options)
with right:
    selected_education = st.selectbox("Education", education_options)

age_range = st.slider(
    "Age range",
    int(df["age"].min()),
    int(df["age"].max()),
    (25, 60),
)

filtered = df[df["age"].between(age_range[0], age_range[1])].copy()
if selected_job != "All":
    filtered = filtered[filtered["job"] == selected_job]
if selected_education != "All":
    filtered = filtered[filtered["education"] == selected_education]

subscription_rate = filtered["y"].eq("yes").mean() if len(filtered) else 0
unknown_contact_rate = filtered["contact"].eq("unknown").mean() if len(filtered) else 0

metric_cols = st.columns(4)
metric_cols[0].metric("Records shown", f"{len(filtered):,}")
metric_cols[1].metric("Subscription rate", f"{subscription_rate * 100:.2f}%")
metric_cols[2].metric("Unknown contact rate", f"{unknown_contact_rate * 100:.2f}%")
metric_cols[3].metric("Overall records", f"{len(df):,}")

chart_left, chart_right = st.columns(2)

with chart_left:
    fig = px.histogram(
        filtered,
        x="age",
        color="y",
        nbins=30,
        title="Age Distribution by Subscription Outcome",
    )
    st.plotly_chart(fig, use_container_width=True)

with chart_right:
    job_summary = filtered.groupby(["job", "y"]).size().reset_index(name="count")
    fig = px.bar(
        job_summary,
        x="job",
        y="count",
        color="y",
        title="Subscription Outcome by Job Type",
    )
    st.plotly_chart(fig, use_container_width=True)

fig = px.box(
    filtered,
    x="y",
    y="balance",
    points="outliers",
    title="Customer Balance by Subscription Outcome",
)
st.plotly_chart(fig, use_container_width=True)

st.subheader("Analytical Output")
st.write(
    "This dashboard currently reports analytical subscription rate by selected segment. "
    "After the model is trained, replace this section with predicted subscription probability."
)

if len(filtered):
    segment_rate = filtered["y"].eq("yes").mean() * 100
    st.success(f"Selected segment subscription rate: {segment_rate:.2f}%")
else:
    st.warning("No records match the selected filters.")

st.subheader("Monitoring Metrics")
first = df.iloc[: len(df) // 2]
second = df.iloc[len(df) // 2 :]
st.dataframe(
    pd.DataFrame(
        {
            "Metric": [
                "First half subscription rate",
                "Second half subscription rate",
                "First half cellular contact rate",
                "Second half cellular contact rate",
            ],
            "Value": [
                f"{first['y'].eq('yes').mean() * 100:.2f}%",
                f"{second['y'].eq('yes').mean() * 100:.2f}%",
                f"{first['contact'].eq('cellular').mean() * 100:.2f}%",
                f"{second['contact'].eq('cellular').mean() * 100:.2f}%",
            ],
        }
    ),
    use_container_width=True,
)

