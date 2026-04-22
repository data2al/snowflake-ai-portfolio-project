import pandas as pd
import plotly.express as px
import streamlit as st

from components.ui import page_header, section_card
from utils.demo_data import get_data_quality_checks, get_quality_score_history

page_header(
    "Data Quality",
    "Observability patterns for freshness, completeness, validity, and remediation.",
)

checks = get_data_quality_checks()
history = get_quality_score_history()

top1, top2, top3 = st.columns(3)
top1.metric("Checks Passing", "46 / 50", "+4")
top2.metric("P1 Incidents", "1", "-2")
top3.metric("Freshness SLA", "99.3%", "+0.8%")

left, right = st.columns([1.25, 1], gap="large")

with left:
    st.markdown("### Quality Score Trend")
    fig = px.line(
        history,
        x="week",
        y="score",
        markers=True,
        color_discrete_sequence=["#b45309"],
    )
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=10, t=10, b=10),
        yaxis_range=[85, 100],
    )
    st.plotly_chart(fig, use_container_width=True)

with right:
    section_card(
        "Coverage Areas",
        [
            "Null-rate drift on critical dimensions",
            "Late-arriving events and freshness thresholds",
            "Primary-key uniqueness and duplicate detection",
            "Accepted value checks on lifecycle status fields",
        ],
    )

st.markdown("### Active Rules")
styled = pd.DataFrame(checks)
st.dataframe(styled, use_container_width=True, hide_index=True)

section_card(
    "Operational Story",
    [
        "Streams capture changed rows that need re-validation.",
        "Tasks trigger quality checks after ingestion and transformation steps.",
        "Failures can write to an alerts table or external notification integration.",
    ],
)
