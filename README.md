# Multi-agent-research-system
# 🧠 ResearchAI — Multi-Agent Research System

ResearchAI is an AI-powered research assistant built with **Python, Streamlit, LangChain, Mistral AI, and Tavily**. It uses a sequence of specialized agents to search the web, extract information from relevant web pages, generate a structured research report, and review the report with constructive feedback.

Enter a research topic in the Streamlit interface and let the research pipeline gather and process information for you.


## ✨ live demo
   https://multi-agent-research-system-9hit.onrender.com/


## ✨ Features

- **Search Agent** — searches the web for recent and relevant information using Tavily.
- **Reader Agent** — selects a relevant URL from the search results and extracts page content.
- **Writer Agent** — creates a structured research report with an introduction, key findings, conclusion, and sources.
- **Critic Agent** — reviews the generated report and provides a score, strengths, areas to improve, and a verdict.
- **Streamlit interface** — provides a dark-themed workspace to enter a topic and view the output.
- **Download report** — download the final report as a Markdown file.
- **Separate result views** — inspect the final report, search results, scraped content, and critic feedback.

## 🏗️ How It Works

The application follows a sequential multi-agent workflow:

```mermaid
flowchart TD
    A[User enters a research topic] --> B[Search Agent]
    B --> C[Tavily web search]
    C --> D[Reader Agent]
    D --> E[Scrape selected web page]
    E --> F[Writer Agent]
    F --> G[Generate structured research report]
    G --> H[Critic Agent]
    H --> I[Score and improvement feedback]
    I --> J[Display results in Streamlit]
    J --> K[Download report as Markdown]
```

### Agent responsibilities

| Agent | Responsibility | Main component |
|---|---|---|
| Search Agent | Finds recent information and source URLs | `web_search` tool |
| Reader Agent | Extracts readable content from a selected URL | `scrape_data` tool |
| Writer Agent | Produces the research report | `writer_chain` |
| Critic Agent | Evaluates the report and suggests improvements | `critic_chain` |

The agents are built with LangChain's agent interface and use the Mistral model configured in `src/agents/agents.py`.

## 🛠️ Tech Stack

- **Python** — application logic
- **Streamlit** — web interface
- **LangChain** — agent orchestration and prompt chains
- **Mistral AI** — language model
- **Tavily** — web search
- **Requests** — HTTP requests to web pages
- **Beautiful Soup** — HTML parsing
- **Readability / Trafilatura** — web content extraction dependencies
- **python-dotenv** — environment variable loading

## 📁 Project Structure

```text
Multi-agent-research-system/
│
├── app.py                      # Streamlit application
├── main.py                     # Command-line pipeline example
├── requirements.txt            # Python dependencies
├── .env                        # API keys (create this locally)
├── .gitignore
│
└── src/
    ├── agents/
    │   └── agents.py           # Search, reader, writer and critic setup
    │
    ├── pipelines/
    │   └── pipeline.py         # Command-line research pipeline
    │
    └── tools/
        └── tools.py            # Tavily search and web scraping tools
```

## ⚙️ Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/param3801/Multi-agent-research-system.git
cd Multi-agent-research-system
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

The current source imports the Mistral LangChain integration, so install it if it is not already included by your dependency set:

```bash
pip install langchain-mistralai
```

### 4. Configure API keys

Create a file named `.env` in the project root:

```env
MISTRAL_API_KEY=your_mistral_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Get API credentials from:

- [Mistral AI](https://console.mistral.ai/)
- [Tavily](https://app.tavily.com/)

**Keep your API keys private.** Do not commit `.env` or publish your keys.

> **Important code configuration note:** In `src/agents/agents.py`, the current code reads the Mistral key using `os.getenv("MISTRAL_API_KEY ")` (there is a trailing space in the variable name). Change it to `os.getenv("MISTRAL_API_KEY")` so it matches the `.env` entry above. Also remove the `print(MISTRAL_API_KEY)` line so the secret is not printed.

## ▶️ Run the Application

Start the Streamlit application from the project root:

```bash
streamlit run app.py
```

Streamlit will display a local URL in the terminal (usually `http://localhost:8501`). Open that URL in your browser.

### Using ResearchAI

1. Open the application in your browser.
2. Enter a research topic in the **Start Your Research** text area.
3. Click **Generate Research Report**.
4. Wait while the Search, Reader, Writer, and Critic stages run.
5. Explore the output using the result tabs:
   - Final Report
   - Search Results
   - Scraped Content
   - Critic Feedback
6. Use **Download Research Report** to save the report as a Markdown file.

## 🖥️ Command-Line Entry Point

The repository also contains `main.py`, which calls `run_research_pipeline()` with a topic defined in that file:

```bash
python main.py
```

To research a different topic through this entry point, edit the `topic` variable in `main.py`.

## 📄 Report Format

The Writer Agent is prompted to organize the report into:

1. **Introduction**
2. **Key Findings** — at least three explained points
3. **Conclusion**
4. **Sources** — URLs found in the research material

The Critic Agent is prompted to return:

- Score out of 10
- Strengths
- Areas to Improve
- One-line verdict

## 🔐 Environment Variables

| Variable | Purpose |
|---|---|
| `MISTRAL_API_KEY` | Authenticates requests to the Mistral language model |
| `TAVILY_API_KEY` | Authenticates Tavily web-search requests |

## ⚠️ Notes and Current Limitations

- Search quality and freshness depend on Tavily results and the selected model.
- Some websites may block automated requests or return limited page content.
- The scraper currently truncates the extracted page text before returning it to the agent.
- The application depends on valid API keys and network access.
- The repository's `requirements.txt` should be kept aligned with every integration imported in `src/agents/agents.py`. In particular, that file currently imports several optional provider integrations; install or remove those imports according to the providers you actually use.
- The Streamlit app (`app.py`) and command-line pipeline (`src/pipelines/pipeline.py`) are separate entry points. Review the pipeline implementation before relying on the CLI output: the current pipeline calls `critic_chain` where the report-generation step appears intended to use `writer_chain`.

## 🚀 Future Improvements

- Add support for multiple LLM providers through configuration.
- Improve URL selection and scrape more than one relevant source.
- Preserve source links and citations alongside individual findings.
- Add retry handling and clearer error messages for failed searches or page extraction.
- Export reports to PDF and DOCX.
- Add research history and report management.

## 🤝 Contributing

Contributions, suggestions, and bug reports are welcome.

1. Fork the repository.
2. Create a feature branch: `git checkout -b feature/your-feature`.
3. Commit your changes: `git commit -m "Add your feature"`.
4. Push the branch: `git push origin feature/your-feature`.
5. Open a Pull Request.

## 📜 License

This project includes a `LICENSE` file. See [LICENSE](LICENSE) for the applicable terms.

---

<p align="center">
  Built with ❤️ using Python, LangChain, Streamlit, Mistral AI, and Tavily.
</p>
