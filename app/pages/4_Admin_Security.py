import pandas as pd
import streamlit as st

from components.ui import page_header, section_card
from utils.demo_data import get_admin_events, get_role_matrix

page_header(
    "Admin & Security",
    "Governance patterns for secure analytics, least privilege, and operational visibility.",
)

left, right = st.columns([1, 1], gap="large")

with left:
    section_card(
        "Security Controls",
        [
            "Dynamic masking policies protect sensitive columns.",
            "Row access policies scope records by region or business unit.",
            "Separate roles divide ingestion, transformation, analyst, and admin duties.",
            "Warehouse, task, and query monitoring help detect cost or access anomalies.",
        ],
    )

with right:
    section_card(
        "Admin Priorities",
        [
            "Track failed tasks and suspended pipes before business hours.",
            "Review role grants and privileged-user activity weekly.",
            "Monitor warehouse spikes against release windows and ingestion schedules.",
            "Use tags and comments to improve auditability across databases and schemas.",
        ],
    )

st.markdown("### Role Matrix")
st.dataframe(pd.DataFrame(get_role_matrix()), use_container_width=True, hide_index=True)

st.markdown("### Recent Admin Events")
st.dataframe(pd.DataFrame(get_admin_events()), use_container_width=True, hide_index=True)
