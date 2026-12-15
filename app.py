import streamlit as st
import json
from dotenv import load_dotenv
from src.workflow import run_research
from src.report import to_markdown

load_dotenv()
st.set_page_config(page_title="Deep Research Agent", page_icon="🔎", layout="wide")
st.title("🔎 Deep Research & Competitor Intelligence Agent")
st.caption("Five-stage LangGraph workflow: planning, web research, competitor analysis, citation checks, and report generation.")

with st.sidebar:
    st.header("Setup")
    st.markdown("Add `TAVILY_API_KEY` and optionally `GROQ_API_KEY` to `.env`.")
    st.warning("Review all source links. AI-generated research may contain errors.")

topic = st.text_input("Company or industry", placeholder="e.g., electric vehicle market in India")
focus = st.text_area("Research focus (optional)", placeholder="Products, pricing, target customers, strengths, weaknesses, recent developments")
count = st.slider("Number of web sources", 5, 12, 8)

if st.button("Start research", type="primary", disabled=not topic.strip()):
    with st.spinner("Research agents are working..."):
        try:
            st.session_state.result = run_research(topic.strip(), focus.strip(), count)
            st.session_state.error = None
        except Exception as exc:
            st.session_state.error = str(exc)

if st.session_state.get("error"):
    st.error(st.session_state.error)

result = st.session_state.get("result")
if result:
    st.divider()
    a, b, c = st.columns(3)
    a.metric("Sources", len(result.get("sources", [])))
    b.metric("Competitors", len(result.get("competitors", [])))
    c.metric("Review flags", len(result.get("verification_flags", [])))

    st.subheader("Research plan")
    for item in result.get("research_plan", []):
        st.write("- " + item)

    st.subheader("Key findings")
    st.write(result.get("key_findings", "No findings available."))

    st.subheader("Competitor comparison")
    if result.get("competitors"):
        st.dataframe(result["competitors"], use_container_width=True, hide_index=True)
    else:
        st.info("No structured competitor records. Configure GROQ_API_KEY and try again.")

    st.subheader("Fact-verification flags")
    for flag in result.get("verification_flags", []):
        st.warning(flag)

    st.subheader("Sources")
    for i, source in enumerate(result.get("sources", []), 1):
        st.markdown(f"{i}. [{source.get('title') or source.get('url')}]({source.get('url')})")
        st.caption((source.get("content") or "")[:450])

    st.download_button("Download report (.md)", to_markdown(result),
                       "deep_research_report.md", "text/markdown")
    st.download_button("Download research data (.json)",
                       json.dumps(result, indent=2, ensure_ascii=False),
                       "deep_research_data.json", "application/json")

st.caption("Educational prototype. Search coverage and analysis depend on API providers and source quality.")
