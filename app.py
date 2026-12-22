import re

import streamlit as st


st.set_page_config(
    page_title="Research Desk",
    page_icon="🔎",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    .stApp {
        background: #f5f7fb;
        color: #172033;
    }
    .main .block-container {
        max-width: 1080px;
        padding: 3rem 2rem 4rem;
    }
    .eyebrow {
        color: #4768df;
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.12em;
        text-transform: uppercase;
        margin-bottom: 0.6rem;
    }
    .hero-title {
        color: #172033;
        font-size: clamp(2.2rem, 5vw, 3.4rem);
        font-weight: 750;
        letter-spacing: -0.045em;
        line-height: 1.08;
        margin: 0;
    }
    .hero-copy {
        color: #64708a;
        font-size: 1.08rem;
        line-height: 1.65;
        margin: 0.9rem 0 1.7rem;
        max-width: 700px;
    }
    div[data-testid="stForm"] {
        background: #ffffff;
        border: 1px solid #e4e9f2;
        border-radius: 18px;
        padding: 1.25rem 1.4rem 1rem;
        box-shadow: 0 12px 35px rgba(27, 44, 82, 0.06);
    }
    div[data-testid="stTextInput"] label {
        color: #26334d;
        font-weight: 650;
    }
    div[data-testid="stTextInput"] input {
        min-height: 3rem;
        border-radius: 10px;
        border-color: #dce3ef;
    }
    div.stButton > button,
    div[data-testid="stFormSubmitButton"] button {
        min-height: 2.85rem;
        border-radius: 10px;
        font-weight: 650;
    }
    div[data-testid="stFormSubmitButton"] button {
        background: #4768df;
        border-color: #4768df;
        color: #ffffff;
    }
    div[data-testid="stFormSubmitButton"] button:hover {
        background: #3655c5;
        border-color: #3655c5;
        color: #ffffff;
    }
    div[data-testid="stTabs"] button {
        font-weight: 600;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="eyebrow">AI-powered research workspace</div>
    <h1 class="hero-title">Go from question<br>to clear report.</h1>
    <p class="hero-copy">
        Search the web, dig into a relevant source, and get a structured report
        with a critique — all in one place.
    </p>
    """,
    unsafe_allow_html=True,
)

with st.form("research_form"):
    topic = st.text_input(
        "What would you like to research?",
        placeholder="For example: How are solid-state batteries advancing?",
    )
    submitted = st.form_submit_button(
        "Generate research report",
        type="primary",
        use_container_width=True,
    )

if submitted:
    if not topic.strip():
        st.warning("Enter a research topic to get started.")
    else:
        st.session_state.pop("research_result", None)
        with st.spinner("Researching your topic — this can take a few minutes..."):
            from pipeline import run_research_pipeline

            st.session_state["research_result"] = run_research_pipeline(topic.strip())
            st.session_state["research_topic"] = topic.strip()

result = st.session_state.get("research_result")
if result:
    st.divider()
    st.subheader(st.session_state.get("research_topic", "Your research report"))
    report_tab, research_tab, critique_tab = st.tabs(
        ["Final report", "Research notes", "Critic review"]
    )

    with report_tab:
        report = result.get("report", "")
        st.markdown(report or "_No report was returned._")
        filename = re.sub(
            r"[^a-zA-Z0-9]+", "-", st.session_state.get("research_topic", "").lower()
        ).strip("-")
        st.download_button(
            "Download report",
            data=report,
            file_name=f"{filename or 'research-report'}.md",
            mime="text/markdown",
        )

    with research_tab:
        search_results, scraped_content = st.tabs(
            ["Web search", "Source deep dive"]
        )
        with search_results:
            st.markdown(result.get("search_results") or "_No search results returned._")
        with scraped_content:
            st.markdown(
                result.get("scraped_content") or "_No source content returned._"
            )

    with critique_tab:
        st.markdown(result.get("feedback") or "_No critique was returned._")
