# 🤖 Jira to Playwright: Multi-Agent QA Workflow

Winning entry for the Agentic AI Competition! This project leverages **CrewAI** and **Streamlit** to automate the generation of Playwright test scripts from Jira User Stories.

## 🌟 Features
- **Requirement Analysis**: Automatically fetches Jira story details.
- **BDD Generation**: Creates Gherkin-style test cases including edge cases.
- **Code Generation**: Produces TypeScript Playwright scripts following Page Object Model.
- **Automated Code Review**: Quality auditor agent optimizes the generated code.
- **Interactive UI**: Modern, glassmorphism-inspired dashboard.

## 🛠️ Tech Stack
- **Framework**: [CrewAI](https://crewai.com)
- **UI**: [Streamlit](https://streamlit.io)
- **LLM**: [Groq](https://groq.com) (Llama 3 70B)
- **Jira SDK**: [atlassian-python-api](https://github.com/atlassian-api/atlassian-python-api)
- **Testing**: Playwright (TypeScript)

## 🚀 Getting Started

### 1. Prerequisites
- Python 3.9+
- A Jira account (Cloud)
- A Groq API Key

### 2. Installation
```bash
# Clone the repository (or navigate to the folder)
pip install -r requirements.txt
```

### 3. Run the App
```bash
streamlit run app.py
```

### 4. Input Details
1. Provide your **Groq API Key** in the sidebar.
2. Enter your **Jira URL, Username, and API Token**.
3. Input the **Jira Issue Key** (e.g., `QA-42`).
4. Click **Generate Test Suite** and watch the agents collaborate!

## 📂 Project Structure
- `app.py`: Main Streamlit application.
- `agents.py`: CrewAI agents definitions.
- `tasks.py`: Sequential pipeline tasks.
- `tools/jira_tool.py`: Custom tool for Jira integration.

## 📄 Output
The workflow produces:
1. `testcases.md`: Gherkin BDD scenarios.
2. `playwright.spec.ts`: Optimized TypeScript test code.
3. A summary report of the agent collaboration.

---
Built with ❤️ by AI for the Future of Quality Engineering.
