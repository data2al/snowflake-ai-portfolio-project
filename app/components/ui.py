from typing import Iterable

import streamlit as st


def inject_styles() -> None:
    st.markdown(
        """
        <style>
            .main .block-container {
                padding-top: 2rem;
                padding-bottom: 3rem;
                max-width: 1200px;
            }
            .hero-card, .section-card, .prompt-card, .response-card {
                border: 1px solid rgba(15, 118, 110, 0.18);
                border-radius: 22px;
                padding: 1.35rem 1.4rem;
                background:
                    radial-gradient(circle at top right, rgba(132, 204, 22, 0.12), transparent 30%),
                    linear-gradient(180deg, rgba(255,255,255,0.95), rgba(248,250,252,0.96));
                box-shadow: 0 14px 40px rgba(15, 23, 42, 0.06);
            }
            .eyebrow {
                letter-spacing: 0.12em;
                text-transform: uppercase;
                font-size: 0.76rem;
                font-weight: 700;
                color: #0f766e;
            }
            .hero-title {
                font-size: 2.35rem;
                line-height: 1.1;
                margin: 0.4rem 0 0.7rem 0;
                color: #0f172a;
            }
            .hero-body {
                font-size: 1.02rem;
                line-height: 1.7;
                color: #334155;
            }
            .tag {
                display: inline-block;
                border-radius: 999px;
                padding: 0.35rem 0.7rem;
                margin: 0.2rem 0.35rem 0 0;
                background: #ecfeff;
                color: #155e75;
                font-size: 0.8rem;
                font-weight: 600;
            }
            .metric-card {
                border-radius: 18px;
                padding: 1rem 1rem;
                background: #0f172a;
                color: white;
                min-height: 110px;
            }
            .metric-label {
                opacity: 0.82;
                font-size: 0.8rem;
                text-transform: uppercase;
                letter-spacing: 0.08em;
            }
            .metric-value {
                font-size: 2rem;
                font-weight: 700;
                margin: 0.3rem 0;
            }
            .metric-caption {
                color: #a7f3d0;
                font-size: 0.85rem;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


def page_header(title: str, subtitle: str) -> None:
    inject_styles()
    st.markdown(f"## {title}")
    st.caption(subtitle)


def hero_card(eyebrow: str, title: str, body: str, tags: Iterable[str]) -> None:
    inject_styles()
    tag_html = "".join(f"<span class='tag'>{tag}</span>" for tag in tags)
    st.markdown(
        f"""
        <div class="hero-card">
            <div class="eyebrow">{eyebrow}</div>
            <div class="hero-title">{title}</div>
            <div class="hero-body">{body}</div>
            <div style="margin-top:0.85rem;">{tag_html}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def metric_strip(metrics: Iterable[dict]) -> None:
    cols = st.columns(len(list(metrics)))
    for col, metric in zip(cols, metrics):
        col.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">{metric['label']}</div>
                <div class="metric-value">{metric['value']}</div>
                <div class="metric-caption">{metric['caption']}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )


def section_card(title: str, items: Iterable[str]) -> None:
    lines = "".join(f"<li>{item}</li>" for item in items)
    st.markdown(
        f"""
        <div class="section-card">
            <h4 style="margin-top:0; color:#0f172a;">{title}</h4>
            <ul style="margin-bottom:0; color:#334155; line-height:1.7;">{lines}</ul>
        </div>
        """,
        unsafe_allow_html=True,
    )


def prompt_box(prompt: str) -> None:
    st.markdown(
        f"""
        <div class="prompt-card">
            <div class="eyebrow">Prompt</div>
            <div style="color:#1e293b; line-height:1.7;">{prompt}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def response_box(response: str) -> None:
    st.markdown("### Simulated Response")
    st.markdown(
        f"""
        <div class="response-card">
            <div style="color:#1e293b; line-height:1.8;">{response}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
