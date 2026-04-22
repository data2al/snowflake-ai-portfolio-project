import streamlit as st

from components.ui import page_header, prompt_box, response_box
from utils.demo_data import build_ai_response_examples

page_header(
    "AI Analyst",
    "A conversational analyst experience inspired by Snowflake Cortex workflows.",
)

example_prompts = [
    "Summarize revenue risk by segment for the last 90 days.",
    "Explain the three largest drivers of churn in simple executive language.",
    "Draft an action plan for underperforming regions using current pipeline data.",
]

st.markdown("### Ask the Analyst")
selected_prompt = st.selectbox("Demo prompt", example_prompts)
custom_prompt = st.text_area(
    "Or write your own prompt",
    value=selected_prompt,
    height=120,
    help="This is a portfolio-safe simulation of a Cortex-style analytical response.",
)

prompt_box(custom_prompt)

responses = build_ai_response_examples()
matched = responses.get(custom_prompt) or responses[selected_prompt]
response_box(matched)

left, right = st.columns(2, gap="large")
with left:
    st.markdown("### Example SQL Pattern")
    st.code(
        """SELECT SNOWFLAKE.CORTEX.COMPLETE(
  'llama3.1-70b',
  CONCAT(
    'Summarize revenue risk by segment. Use concise executive language. Data: ',
    OBJECT_CONSTRUCT(*)::STRING
  )
)
FROM ANALYTICS.MART_EXECUTIVE_KPIS;""",
        language="sql",
    )
with right:
    st.markdown("### Why It Works")
    st.markdown(
        "\n".join(
            [
                "- Keeps data close to governed Snowflake objects.",
                "- Supports summarization, explanation, and action-oriented analysis.",
                "- Can be paired with semantic layers or curated marts for safer responses.",
            ]
        )
    )
