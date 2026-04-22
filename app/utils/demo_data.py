from __future__ import annotations

from typing import Dict, List

import pandas as pd


def get_project_metrics() -> List[dict]:
    return [
        {"label": "Dashboards", "value": "4", "caption": "Executive, AI, quality, and admin views"},
        {"label": "SQL Assets", "value": "8", "caption": "Setup, marts, governance, and monitoring"},
        {"label": "Demo Time", "value": "12 min", "caption": "Fast enough for recruiter or stakeholder walkthroughs"},
    ]


def get_timeline_items() -> List[dict]:
    return [
        {"phase": "Phase 1", "details": "Create databases, schemas, and base ingestion objects."},
        {"phase": "Phase 2", "details": "Build transformations, marts, and executive analytics views."},
        {"phase": "Phase 3", "details": "Layer in Cortex prompts, quality checks, and governance controls."},
    ]


def get_kpi_summary() -> List[dict]:
    return [
        {"label": "Revenue", "value": "$8.4M", "delta": "+7.2%"},
        {"label": "NRR", "value": "114%", "delta": "+3.4 pts"},
        {"label": "Gross Margin", "value": "68.1%", "delta": "+1.2 pts"},
        {"label": "Pipeline SLA", "value": "17 min", "delta": "-5 min"},
    ]


def get_monthly_revenue() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
            "revenue_m": [6.2, 6.5, 6.9, 7.3, 7.8, 8.4],
        }
    )


def get_segment_performance() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "segment": ["Enterprise", "Mid-Market", "SMB", "Partners"],
            "revenue_share": [42, 28, 18, 12],
        }
    )


def build_ai_response_examples() -> Dict[str, str]:
    return {
        "Summarize revenue risk by segment for the last 90 days.": (
            "Enterprise remains the strongest segment, but renewal concentration risk is rising in "
            "two large accounts representing 11% of upcoming quarter revenue. Mid-market showed the "
            "largest softening in conversion rate, down 4.2 points, which suggests pricing pressure "
            "or weaker qualification. SMB volume is healthy but margin contribution fell due to higher "
            "support costs. The immediate recommendation is to focus leadership attention on enterprise "
            "renewal plans and tighten mid-market opportunity scoring."
        ),
        "Explain the three largest drivers of churn in simple executive language.": (
            "First, onboarding delays are increasing the chance that new customers fail to reach value "
            "quickly. Second, lower-product-usage accounts are not receiving enough targeted outreach "
            "before renewal windows. Third, a small group of price-sensitive mid-market customers are "
            "reacting to packaging changes. In plain terms: customers leave when time-to-value slips, "
            "engagement weakens, and pricing changes are not paired with clear value messaging."
        ),
        "Draft an action plan for underperforming regions using current pipeline data.": (
            "Prioritize the two lowest-converting regions with a 30-day recovery plan. Reassign senior "
            "sales engineering coverage to late-stage enterprise deals, launch a targeted enablement "
            "campaign for discovery and qualification quality, and review pricing exceptions weekly. "
            "Track win rate, sales-cycle length, and average discount at a regional level so leaders can "
            "see whether execution improves within one reporting cycle."
        ),
    }


def get_data_quality_checks() -> List[dict]:
    return [
        {"Rule": "orders.order_id unique", "Status": "Pass", "Severity": "High", "Last Run": "08:05 ET"},
        {"Rule": "customers.email not null", "Status": "Pass", "Severity": "High", "Last Run": "08:05 ET"},
        {"Rule": "payments.status accepted values", "Status": "Warn", "Severity": "Medium", "Last Run": "08:06 ET"},
        {"Rule": "subscriptions.freshness < 30 min", "Status": "Pass", "Severity": "High", "Last Run": "08:06 ET"},
        {"Rule": "regions.lookup coverage", "Status": "Fail", "Severity": "Low", "Last Run": "08:07 ET"},
    ]


def get_quality_score_history() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "week": ["W1", "W2", "W3", "W4", "W5", "W6"],
            "score": [91.2, 92.8, 93.6, 94.1, 95.0, 96.4],
        }
    )


def get_role_matrix() -> List[dict]:
    return [
        {"Role": "PORTFOLIO_ADMIN", "Purpose": "Environment setup and governance", "Access": "Full"},
        {"Role": "PORTFOLIO_INGEST", "Purpose": "Stages, pipes, and landing tables", "Access": "Write raw"},
        {"Role": "PORTFOLIO_TRANSFORM", "Purpose": "Streams, tasks, and marts", "Access": "Transform curated"},
        {"Role": "PORTFOLIO_ANALYST", "Purpose": "Views, BI, and AI prompts", "Access": "Read marts"},
    ]


def get_admin_events() -> List[dict]:
    return [
        {"Timestamp": "2026-04-21 07:55", "Event": "Task lag threshold crossed", "Owner": "PORTFOLIO_TRANSFORM"},
        {"Timestamp": "2026-04-21 07:40", "Event": "Masking policy applied to email column", "Owner": "PORTFOLIO_ADMIN"},
        {"Timestamp": "2026-04-21 07:18", "Event": "Warehouse auto-resume observed", "Owner": "SYSADMIN"},
    ]
