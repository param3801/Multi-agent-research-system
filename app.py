import streamlit as st
from src.agents.agents import (
    build_reader_agent,
    build_search_agent,
    writer_chain,
    critic_chain,
)

# --- Page Configuration ---
st.set_page_config(
    page_title="Multi-Agent Research System",
    page_icon="🔍",
    layout="wide",
)

st.title("🔍 Multi-Agent AI Research System")
st.markdown(
    "Enter a research topic below. The pipeline will **search** the web, "
    "**scrape** the most relevant source, **write** a structured report, and **critique** it."
)

# --- Sidebar Settings ---
with st.sidebar:
    st.header("⚙️ Pipeline Settings")
    recursion_limit = st.slider(
        "Agent Max Steps (Recursion Limit)",
        min_value=4,
        max_value=20,
        value=10,
        help="Prevents agents from getting stuck in infinite tool-calling loops.",
    )
    scrape_char_limit = st.number_input(
        "Search Context Passed to Reader (chars)",
        min_value=500,
        max_value=5000,
        value=1500,
        step=250,
    )
    st.divider()
    st.caption("Pipeline Flow: Search Agent → Reader Agent → Writer → Critic")

# --- Session State Initialization ---
if "research_state" not in st.session_state:
    st.session_state.research_state = None
if "last_topic" not in st.session_state:
    st.session_state.last_topic = ""

# --- Main Input Form ---
with st.form("research_form"):
    topic = st.text_input(
        "Research Topic",
        placeholder="e.g., Latest advancements in Solid-State Batteries 2026",
    )
    submitted = st.form_submit_button("🚀 Start Research", use_container_width=True)


def run_research_with_ui(topic: str, recursion_limit: int, scrape_char_limit: int) -> dict:
    """Runs the 4-stage multi-agent pipeline with live Streamlit status updates."""
    state = {}
    config = {"recursion_limit": recursion_limit}

    with st.status(f"Researching: **{topic}**...", expanded=True) as status:
        # 1. Search Agent
        st.write("🌐 **Agent 1 (Search):** Searching the web and collecting URLs...")
        search_agent = build_search_agent()
        search_result = search_agent.invoke(
            {
                "messages": [
                    (
                        "user",
                        f"Find recent, reliable, and detailed information with URLs about: {topic}",
                    )
                ]
            },
            config=config,
        )
        state["search_results"] = search_result["messages"][-1].content
        st.write("✅ **Agent 1:** Search complete.")

        # 2. Reader Agent
        st.write("📄 **Agent 2 (Reader):** Selecting and scraping the best URL...")
        reader_agent = build_reader_agent()
        reader_result = reader_agent.invoke(
            {
                "messages": [
                    (
                        "user",
                        f"Based on the following search results about '{topic}', "
                        f"pick the most relevant URL and scrape it for deeper content.\n\n"
                        f"Search Results:\n{state['search_results'][:scrape_char_limit]}",
                    )
                ]
            },
            config=config,
        )
        state["scrap_content"] = reader_result["messages"][-1].content
        st.write("✅ **Agent 2:** Content scraped.")

        # 3. Writer Chain
        st.write("✍️ **Agent 3 (Writer):** Drafting final research report...")
        research_combined = (
            f"SEARCH RESULTS:\n{state['search_results']}\n\n"
            f"DETAILED SCRAPED CONTENT:\n{state['scrap_content']}"
        )
        report_response = writer_chain.invoke(
            {
                "topic": topic,
                "research": research_combined,
            }
        )
        state["report"] = (
            report_response.content
            if hasattr(report_response, "content")
            else str(report_response)
        )
        st.write("✅ **Agent 3:** Report drafted.")

        # 4. Critic Chain
        st.write("🧐 **Agent 4 (Critic):** Reviewing and evaluating the report...")
        feedback_response = critic_chain.invoke({"report": state["report"]})
        state["feedback"] = (
            feedback_response.content
            if hasattr(feedback_response, "content")
            else str(feedback_response)
        )
        st.write("✅ **Agent 4:** Review complete.")

        status.update(label="✅ Research Pipeline Complete!", state="complete", expanded=False)

    return state


# --- Trigger Execution ---
if submitted:
    if not topic.strip():
        st.warning("Please enter a research topic first.")
    else:
        try:
            st.session_state.research_state = run_research_with_ui(
                topic.strip(), recursion_limit, scrape_char_limit
            )
            st.session_state.last_topic = topic.strip()
        except Exception as e:
            st.error(f"Pipeline failed with error: {e}")

# --- Display Results ---
if st.session_state.research_state:
    res = st.session_state.research_state

    st.divider()
    st.subheader(f"Results for: {st.session_state.last_topic}")

    tab_report, tab_critic, tab_search, tab_scrape = st.tabs(
        [
            "📑 Final Report",
            "🧐 Critic Feedback",
            "🌐 Search Results",
            "📄 Scraped Content",
        ]
    )

    with tab_report:
        st.markdown(res["report"])
        st.download_button(
            label="⬇️ Download Report (.md)",
            data=res["report"],
            file_name=f"{st.session_state.last_topic.lower().replace(' ', '_')}_report.md",
            mime="text/markdown",
        )

    with tab_critic:
        st.info("Quality & Accuracy Review from Critic Agent")
        st.markdown(res["feedback"])

    with tab_search:
        st.markdown(res["search_results"])

    with tab_scrape:
        st.markdown(res["scrap_content"])
