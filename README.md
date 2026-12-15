# 🔎 Multi-Agent Deep Research & Competitor Intelligence System

An AI-powered multi-agent research platform that automates company research, competitor identification, market analysis, and report generation using Agentic AI.

Built with **Python, LangGraph, LangChain, Groq, Tavily, and Streamlit**, the system uses five specialized AI agents to collect web information, analyze competitors, verify findings, and generate structured research reports with source citations.

---

## 📌 Project Overview

Market research and competitor analysis often require significant time and manual effort to collect information, compare companies, and prepare reports.

This project addresses that challenge through a **Multi-Agent AI Architecture**, where multiple specialized agents collaborate to perform different research tasks through an automated workflow.

Users can enter a company name or industry, specify their research requirements, and receive a detailed research report based on collected web sources.

## ✨ Key Features

- **Automated Research Planning:** Creates research objectives and relevant search queries based on user input.
- **Web Research:** Collects relevant information from online sources using Tavily Search API.
- **Competitor Identification:** Identifies major competitors within a selected industry.
- **Competitor Analysis:** Compares products, pricing, services, strengths, and weaknesses.
- **Fact Verification:** Checks research findings against collected sources and identifies unsupported claims.
- **Automated Report Generation:** Generates structured research reports with source references.
- **Interactive Dashboard:** Provides a user-friendly interface using Streamlit.
- **Report Export:** Allows users to download research results in Markdown and JSON formats.

## 🤖 Multi-Agent Architecture

The system follows a five-stage workflow orchestrated using **LangGraph**.

### 1. Planner Agent
- Understands the user's research requirements.
- Creates a structured research plan.
- Generates relevant search queries.

### 2. Web Research Agent
- Searches the web using Tavily.
- Collects relevant information from multiple sources.
- Organizes the retrieved research findings.

### 3. Competitor Analysis Agent
- Identifies major competitors.
- Analyzes products, pricing, and services.
- Evaluates company strengths and weaknesses.

### 4. Fact Verification Agent
- Checks whether research claims have supporting sources.
- Identifies unsupported or weakly sourced information.
- Improves the reliability of the research output.

### 5. Report Generation Agent
- Combines the outputs from previous agents.
- Organizes findings into structured sections.
- Generates the final research report with source citations.

### Workflow

```text
              User Input
                  |
                  v
             Planner Agent
                  |
                  v
          Web Research Agent
                  |
                  v
       Competitor Analysis Agent
                  |
                  v
        Fact Verification Agent
                  |
                  v
        Report Generation Agent
                  |
                  v
           Final Research Report
```

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangGraph | Multi-agent workflow orchestration |
| LangChain | LLM integration and application development |
| Groq API | LLM-powered reasoning and analysis |
| Tavily API | Web search and information retrieval |
| RAG | Retrieval-augmented research context |
| Streamlit | Interactive web application |

## 📂 Project Structure

```text
Multi-Agent-Deep-Research-Competitor-Intelligence/
│
├── app.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
│
└── src/
    ├── __init__.py
    ├── state.py
    ├── llm.py
    ├── planner_agent.py
    ├── search_agent.py
    ├── analysis_agent.py
    ├── verification_agent.py
    ├── report_agent.py
    ├── workflow.py
    └── report.py
```

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10 or later
- Visual Studio Code
- Groq API Key
- Tavily API Key

### Step 1: Clone the Repository

```bash
git clone https://github.com/reethikakalvacherla797-blip/Multi-Agent-Deep-Research-Competitor-Intelligence-System.git
```

Navigate to the project directory:

```bash
cd Multi-Agent-Deep-Research-Competitor-Intelligence
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment on Windows:

```bash
.venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure API Keys

Create a `.env` file in the project root directory.

Copy the configuration from `.env.example`:

```env
TAVILY_API_KEY=your_tavily_api_key
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b
```

Replace the placeholder values with your actual API keys.


### Step 5: Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🚀 How to Use

1. Open the application.
2. Enter a company name or industry in the research input field.
3. Specify the research focus, such as products, pricing, competitors, strengths, and weaknesses.
4. Select the required number of web sources.
5. Click the research button.
6. Allow the five AI agents to execute their respective tasks.
7. View the research plan, collected information, competitor analysis, and verification results.
8. Review and download the final research report.

## 💡 Example Research Query

**Input:**

```text
Analyze the AI industry and identify the major
competitors of OpenAI.
```

**Research Focus:**

```text
Products, pricing, target customers, strengths,
weaknesses, and recent developments.
```

**Expected Output:**

- Research objectives and search queries.
- Relevant web research findings.
- Major competitor identification.
- Product and pricing comparisons.
- Strengths and weaknesses analysis.
- Fact verification results.
- Final research report with source citations.

## 🎯 Project Objectives

- Automate market research using Agentic AI.
- Demonstrate collaboration between multiple specialized AI agents.
- Simplify competitor identification and analysis.
- Improve research traceability through source verification.
- Generate structured business intelligence reports efficiently.

## 🔮 Future Enhancements

- Add support for PDF research report generation.
- Integrate additional web search providers.
- Implement advanced RAG-based document retrieval.
- Add interactive competitor comparison charts.
- Introduce historical market trend analysis.
- Improve source credibility evaluation.



**Note:** This is an educational research prototype. Research accuracy, source availability, and analysis quality depend on the connected APIs, retrieved information, and underlying LLM.
