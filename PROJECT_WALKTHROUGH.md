# Walkthrough: Jira to Playwright Multi-Agent Workflow

This document provides a detailed overview of the solution built for the Agentic AI Competition.

## 1. The Multi-Agent Workflow

The system is designed as a sequential pipeline where four specialized agents collaborate to transform a Jira requirement into executable code.

### The Agents & Their Roles
1. **Requirements Specialist (JiraFetcher)**:
   - **Tool**: `JiraFetcherTool` (Custom tool using `atlassian-python-api`).
   - **Goal**: Connects to the Jira Cloud instance, retrieves the issue by key, and extracts the Summary, Description, and Acceptance Criteria. This establishes the "Source of Truth" for the rest of the workflow.

2. **QA Automation Architect (TestCaseGenerator)**:
   - **Goal**: Takes the raw requirements and writes structured BDD (Gherkin) test cases.
   - **Output**: Markdown content with `Feature`, `Scenario`, `Given`, `When`, `Then` blocks. It is instructed to include edge cases and negative scenarios.

3. **Senior Playwright Developer (PlaywrightGenerator)**:
   - **Goal**: Translates the Gherkin steps into TypeScript code using the Playwright framework.
   - **Philosophy**: Employs Page Object Model (POM) patterns to ensure high maintainability and readability.

4. **Security and Quality Auditor (CodeReviewer)**:
   - **Goal**: Performs a static analysis of the generated code.
   - **Action**: Fixes potential syntax errors, optimizes selectors, and ensures the code follows asynchronous best practices before providing the final output.

## 2. Technical Implementation Details

### Custom Tooling
The `tools/jira_tool.py` uses the standard `atlassian-python-api`. This was chosen for its reliability and ease of configuration. It handles API authentication via a Jira API Token.

### LLM Orchestration
The workflow uses **CrewAI** for orchestration. Unlike simple chains, CrewAI allows agents to have specific backstories and roles, which significantly improves the quality of the LLM output by setting the correct context for each step.

### UI Experience
Built with **Streamlit**, the UI features:
- **Glassmorphism Design**: Custom CSS for a premium, dark-themed feel.
- **Session Management**: Securely handles API keys without persisting them to disk (unless manually added to `.env`).
- **Live Status Updates**: Uses `st.status` to show the agent's real-time progress.

## 3. How to Win the First Prize

To impress the judges, the following "Extra Mile" features were added:
- **Downloadable Assets**: The ability to download the generated `.md` and `.spec.ts` files directly.
- **Code Optimization**: The inclusion of a dedicated `CodeReviewer` agent ensures the output is "production-ready."
- **Comprehensive Scopes**: The prompt engineering for agents explicitly requests edge cases and boundary value analysis.

## 4. Running the Project

1. Install dependencies: `pip install -r requirements.txt`
2. Run the dashboard: `streamlit run app.py`
3. Enter credentials and click **Generate**!
