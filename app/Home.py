import streamlit as st

from components.ui import hero_card, metric_strip, section_card
from utils.config import APP_TITLE, PAGE_ICON, PORTFOLIO_NAME, PROJECT_SUMMARY, PROJECT_TAGS
from utils.demo_data import get_project_metrics, get_timeline_items

st.set_page_config(
    page_title=APP_TITLE,
    page_icon=PAGE_ICON,
    layout="wide",
    initial_sidebar_state="expanded",
)


def render_sidebar() -> None:
    st.sidebar.title("Snowflake AI Portfolio")
    st.sidebar.caption("Demo project by " + PORTFOLIO_NAME)
    st.sidebar.markdown("### Included Pages")
    st.sidebar.markdown(
        "\n".join(
            [
                "- Home",
                "- KPI Dashboard",
                "- AI Analyst",
                "- Data Quality",
                "- Admin & Security",
            ]
        )
    )
    st.sidebar.markdown("### Stack")
    st.sidebar.markdown(
        "\n".join(
            [
                "- Streamlit",
                "- Snowflake SQL",
                "- Cortex AI patterns",
                "- GitHub Pages",
            ]
        )
    )


def render_overview() -> None:
    hero_card(
        eyebrow="Snowflake + Streamlit Portfolio",
        title="Executive-ready analytics demo built for GitHub Pages and live walkthroughs",
        body=PROJECT_SUMMARY,
        tags=PROJECT_TAGS,
    )

    metrics = get_project_metrics()
    metric_strip(metrics)

    left, right = st.columns([1.2, 1], gap="large")
    with left:
        section_card(
            "What This Project Shows",
            [
                "A realistic Snowflake architecture with raw, curated, and mart layers.",
                "An AI analyst experience using Cortex-style prompts and guided summaries.",
                "Data quality and observability patterns with checks, alerts, and remediation paths.",
                "Governance examples including masking, row access, role design, and admin monitoring.",
            ],
        )
    with right:
        section_card(
            "Suggested Demo Flow",
            [
                "Start on the KPI Dashboard to frame business impact.",
                "Open AI Analyst to show natural-language analysis for stakeholders.",
                "Move to Data Quality to explain trust, SLAs, and lineage-aware checks.",
                "Close in Admin & Security with governance and operational readiness.",
            ],
        )

    st.markdown("### Delivery Timeline")
    for item in get_timeline_items():
        st.markdown(f"**{item['phase']}**  \n{item['details']}")


def render_architecture_notes() -> None:
    st.markdown("### Architecture Snapshot")
    c1, c2 = st.columns(2, gap="large")
    with c1:
        section_card(
            "Data Platform",
            [
                "Landing data enters external or internal stages.",
                "Pipes and tasks automate ingestion and transformation.",
                "Streams capture CDC changes for incremental processing.",
                "Business marts power dashboards and AI-driven summaries.",
            ],
        )
    with c2:
        section_card(
            "Portfolio Assets",
            [
                "SQL scripts align to a step-by-step Snowflake setup path.",
                "Synthetic generators create repeatable demo data.",
                "The GitHub Pages site acts as a public project teaser.",
                "The Streamlit app acts as the interactive project showcase.",
            ],
        )


render_sidebar()
render_overview()
render_architecture_notes()
