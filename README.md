# Research Desk

**Turn a research question into a sourced report—with a source deep dive and an AI critique.**

Research Desk is a Streamlit application that coordinates a small AI research workflow. Enter a topic to search the web, inspect a relevant source, generate a structured report, and review it with a separate critic step.

![Research Desk topic input](assets/1.png)

## What it does

- **Searches the web** for up to five results using Tavily.
- **Reads a source in depth** by selecting a relevant search result and extracting page text.
- **Writes a structured report** with an introduction, key findings, conclusion, and source links.
- **Critiques the report** with a score, strengths, areas to improve, and a short verdict.
- **Shows the workflow outputs** in separate tabs for the final report, research notes, and critic review.
- **Downloads the report** as a Markdown file.

## Screenshots

| Generated report | Search notes |
| --- | --- |
| ![Generated research report](assets/2.png) | ![Web search research notes](assets/3.png) |

| Source deep dive | Critic review |
| --- | --- |
| ![Scraped source deep dive](assets/4.png) | ![AI critic review](assets/5.png) |

## How the workflow is organized

```text
Topic
  └─ Tavily web search
      └─ Select a relevant URL and extract page text
          └─ Generate a structured report
              └─ Review the report with a critic
```

The Streamlit interface is in `app.py`. The orchestration is in `pipeline.py`, the agents and writing chains are in `agents.py`, and the search and page-reading tools are in `tools.py`.

## Run locally

### Requirements

- Python 3.10 or later
- An OpenAI API key
- A Tavily API key

### Setup

Clone the repository and change into its directory:

```bash
git clone https://github.com/Krysis23/Multi-Agent-Research-System.git
cd Multi-Agent-Research-System
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS/Linux or Git Bash:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Create a `.env` file in the project root and add your API keys:

```env
OPENAI_API_KEY=your_openai_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Start the app:

```bash
streamlit run app.py
```

Streamlit will print a local URL (usually `http://localhost:8501`) to open in your browser.

> **Keep API keys private.** The `.env` file is listed in `.gitignore`. Never commit real keys; if a key has been exposed, revoke it with its provider and create a replacement.

## Project structure

```text
.
├── agents.py        # Search, reader, report-writer, and critic setup
├── app.py           # Streamlit interface
├── pipeline.py      # End-to-end research workflow
├── tools.py         # Tavily search and webpage text extraction
├── requirements.txt
└── assets/          # Application screenshots
```

## Notes and limitations

- Research quality depends on search results, the selected webpage, and the language model. Verify important claims and citations against the original sources.
- Some websites may block automated requests or provide limited page content.
- API usage may incur charges according to your OpenAI and Tavily plans.

## Built with

Python · Streamlit · LangChain · OpenAI · Tavily · Beautiful Soup
