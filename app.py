
import streamlit as st
from src.agents.agents import (
    build_reader_agent,
    build_search_agent,
    writer_chain,
    critic_chain
)


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="ResearchAI | AI Research Assistant",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.stApp {
    background: #0e1117;
    color: #ffffff;
}

.block-container {
    padding-top: 2rem;
    max-width: 1200px;
}

.hero {
    padding: 35px;
    border-radius: 20px;
    background: linear-gradient(120deg, #172554, #312e81, #164e63);
    margin-bottom: 30px;
}

.hero h1 {
    font-size: 42px;
    font-weight: 800;
    color: white;
}

.hero p {
    color: #dbeafe;
    font-size: 17px;
}

.agent-card {
    background: #1c2333;
    border: 1px solid #30394d;
    border-radius: 15px;
    padding: 20px;
    min-height: 130px;
}

.agent-card h3 {
    color: #93c5fd;
    margin-bottom: 8px;
}

.agent-card p {
    color: #cbd5e1;
    font-size: 14px;
}

.section-title {
    font-size: 23px;
    font-weight: 700;
    margin-top: 25px;
    margin-bottom: 15px;
}

div.stButton > button {
    background: linear-gradient(90deg, #2563eb, #7c3aed);
    color: white;
    border: none;
    border-radius: 10px;
    height: 48px;
    font-weight: 700;
    width: 100%;
}

div.stButton > button:hover {
    border: 1px solid #93c5fd;
    color: white;
}

[data-testid="stSidebar"] {
    background: #111827;
}

</style>
""", unsafe_allow_html=True)


# ---------------- SESSION STATE ----------------

if "research_data" not in st.session_state:
    st.session_state.research_data = None


# ---------------- HEADER ----------------

st.markdown("""
<div class="hero">
    <h1>🧠 ResearchAI</h1>
    <p>Your intelligent multi-agent research assistant.</p>
    <p>Discover information, analyze sources and generate
    detailed research reports automatically.</p>
</div>
""", unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.title("⚙️ Workspace")

    st.markdown("---")

    st.markdown("### 🤖 AI Agents")

    st.success("🔍 Search Agent")
    st.success("📖 Reader Agent")
    st.success("✍️ Writer Agent")
    st.success("🛡️ Critic Agent")

    st.markdown("---")

    st.markdown("### About")

    st.caption(
        "ResearchAI uses multiple AI agents to "
        "automatically perform research and generate reports."
    )


# ---------------- AGENT CARDS ----------------

st.markdown(
    '<div class="section-title">🚀 Research Pipeline</div>',
    unsafe_allow_html=True
)

col1, col2, col3, col4 = st.columns(4)

agents = [
    ("🔍", "Search Agent", "Find reliable information"),
    ("📖", "Reader Agent", "Extract website content"),
    ("✍️", "Writer Agent", "Create research reports"),
    ("🛡️", "Critic Agent", "Review final reports")
]

for col, agent in zip([col1, col2, col3, col4], agents):

    with col:
        st.markdown(f"""
        <div class="agent-card">
            <h3>{agent[0]} {agent[1]}</h3>
            <p>{agent[2]}</p>
        </div>
        """, unsafe_allow_html=True)


# ---------------- INPUT SECTION ----------------

st.markdown(
    '<div class="section-title">🔎 Start Your Research</div>',
    unsafe_allow_html=True
)

topic = st.text_area(
    "Enter your research topic",
    placeholder="Example: Impact of Artificial Intelligence on Education...",
    height=100
)

start = st.button(
    "✨ Generate Research Report",
    use_container_width=True
)


# ---------------- RESEARCH PIPELINE ----------------

def run_research_pipeline(topic):

    state = {}

    # AGENT 1: SEARCH

    with st.status("🔍 Search Agent is finding reliable sources...",
                   expanded=True) as status:

        search_agent = build_search_agent()

        search_result = search_agent.invoke({
            "messages": [
                ("user",
                 f"Find recent, reliable and detailed information "
                 f"about the topic {topic}")
            ]
        })

        state["search_results"] = (
            search_result["messages"][-1].content
        )

        st.write("Search completed successfully.")

        # AGENT 2: READER

        st.write("📖 Reader Agent is extracting website content...")

        reader_agent = build_reader_agent()

        reader_result = reader_agent.invoke({
            "messages": [
                (
                    "user",
                    f"Based on the following search results about '{topic}', "
                    f"pick the most relevant URL and scrape it for deeper "
                    f"content.\n\n"
                    f"Search Results:\n"
                    f"{state['search_results'][:800]}"
                )
            ]
        })

        state["scrap_content"] = (
            reader_result["messages"][-1].content
        )

        # AGENT 3: WRITER

        st.write("✍️ Writer Agent is generating your research report...")

        research_combined = (
            f"SEARCH RESULTS:\n{state['search_results']}\n\n"
            f"DETAILED SCRAPED CONTENT:\n{state['scrap_content']}"
        )

        state["report"] = writer_chain.invoke({
            "topic": topic,
            "research": research_combined
        })

        # AGENT 4: CRITIC

        st.write("🛡️ Critic Agent is reviewing the report...")

        state["feedback"] = critic_chain.invoke({
            "report": state["report"]
        })

        status.update(
            label="✅ Research completed successfully!",
            state="complete",
            expanded=False
        )

    return state


# ---------------- RUN BUTTON ----------------

if start:

    if not topic.strip():

        st.warning("⚠️ Please enter a research topic first.")

    else:

        try:

            with st.spinner("Your AI agents are working..."):

                st.session_state.research_data = (
                    run_research_pipeline(topic)
                )

            st.balloons()
            st.success("Research report generated successfully!")

        except Exception as e:

            st.error(f"Something went wrong: {str(e)}")


# ---------------- DISPLAY RESULTS ----------------

if st.session_state.research_data:

    data = st.session_state.research_data

    st.markdown("---")

    st.markdown(
        '<div class="section-title">📊 Research Results</div>',
        unsafe_allow_html=True
    )

    # RESULTS TABS

    tab1, tab2, tab3, tab4 = st.tabs([
        "📄 Final Report",
        "🔍 Search Results",
        "📖 Scraped Content",
        "🛡️ Critic Feedback"
    ])

    with tab1:

        st.markdown("## 📄 Final Research Report")

        st.markdown(data["report"])

        st.download_button(
            "⬇️ Download Research Report",
            data=str(data["report"]),
            file_name="research_report.md",
            mime="text/markdown"
        )

    with tab2:

        st.markdown("## 🔍 Search Results")

        st.markdown(data["search_results"])

    with tab3:

        st.markdown("## 📖 Scraped Website Content")

        st.markdown(data["scrap_content"])

    with tab4:

        st.markdown("## 🛡️ Critic Feedback")

        st.markdown(data["feedback"])

    st.markdown("---")

    st.caption("Made with ❤️Param using Streamlit and Multi-Agent AI")
