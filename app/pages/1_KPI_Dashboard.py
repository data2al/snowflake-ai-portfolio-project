import pandas as pd
import plotly.express as px
import streamlit as st

from components.ui import page_header, section_card
from utils.demo_data import get_kpi_summary, get_monthly_revenue, get_segment_performance

page_header(
    "KPI Dashboard",
    "A polished executive dashboard for revenue, retention, and operating efficiency.",
)

summary = get_kpi_summary()
cols = st.columns(len(summary))
for col, metric in zip(cols, summary):
    col.metric(metric["label"], metric["value"], metric["delta"])

monthly = get_monthly_revenue()
segment = get_segment_performance()

left, right = st.columns([1.3, 1], gap="large")

with left:
    st.markdown("### Revenue Trend")
    fig = px.area(
        monthly,
        x="month",
        y="revenue_m",
        color_discrete_sequence=["#0f766e"],
        markers=True,
    )
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=10, t=10, b=10),
        yaxis_title="Revenue ($M)",
        xaxis_title="Month",
    )
    st.plotly_chart(fig, use_container_width=True)

with right:
    st.markdown("### Segment Contribution")
    pie = px.pie(
        segment,
        names="segment",
        values="revenue_share",
        hole=0.55,
        color_discrete_sequence=["#155e75", "#0f766e", "#84cc16", "#f59e0b"],
    )
    pie.update_layout(margin=dict(l=10, r=10, t=10, b=10))
    st.plotly_chart(pie, use_container_width=True)

st.markdown("### Performance Detail")
detail = pd.DataFrame(
    [
        {"Metric": "Gross revenue", "Current": "$8.4M", "Target": "$8.0M", "Status": "Ahead"},
        {"Metric": "Net retention", "Current": "114%", "Target": "110%", "Status": "Ahead"},
        {"Metric": "Pipeline SLA", "Current": "17 min", "Target": "< 20 min", "Status": "On Track"},
        {"Metric": "Forecast accuracy", "Current": "96.1%", "Target": "95.0%", "Status": "Ahead"},
    ]
)
st.dataframe(detail, use_container_width=True, hide_index=True)

section_card(
    "Presenter Notes",
    [
        "This page is intentionally executive-friendly: fast to scan, low on jargon, and outcome focused.",
        "In a live demo, pair these KPIs with the marts defined in `sql/05_views_marts.sql`.",
        "The mock metrics are generated locally so the app still works without a Snowflake connection.",
    ],
)
