from crewai import Agent, LLM
from tools.jira_tool import JiraFetcherTool
import os

def create_agents(config):
    """Creates the agents with the provided configuration."""
    
    # Use the CrewAI LLM class which is more robust for configuration
    # The 'groq/' prefix tells CrewAI to use the Groq provider.
    llm = LLM(
        model="groq/llama-3.3-70b-versatile",
        api_key=config.get("groq_api_key") or os.getenv("GROQ_API_KEY"),
        temperature=0.7
    )

    # Agent 1: JiraFetcher
    jira_fetcher = Agent(
        role='Requirements Specialist',
        goal='You MUST use the Jira Issue Fetcher tool to fetch the actual story details for the provided issue key. Do not provide generic information.',
        backstory='You are a precise data retriever. You never assume details; you always use your tools to get the latest information from Jira.',
        tools=[JiraFetcherTool()],
        llm=llm,
        verbose=True,
        allow_delegation=False
    )

    # Agent 2: TestCaseGenerator
    test_case_generator = Agent(
        role='QA Automation Architect',
        goal='Create comprehensive BDD/Gherkin test cases based on user stories',
        backstory='You have a sharp eye for edge cases. You transform vague requirements into precise, executable BDD scenarios that cover positive, negative, and boundary conditions.',
        llm=llm,
        verbose=True
    )

    # Agent 3: PlaywrightGenerator
    playwright_generator = Agent(
        role='Senior Playwright Developer',
        goal='Convert Gherkin test cases into high-quality Playwright TypeScript code',
        backstory='You are a TypeScript wizard. You write clean, maintainable, and robust Playwright scripts. You follow Page Object Model (POM) best practices and handle asynchronous operations perfectly.',
        llm=llm,
        verbose=True
    )

    # Agent 4: CodeReviewer
    code_reviewer = Agent(
        role='Security and Quality Auditor',
        goal='Review generated code for bugs, improvements, and security vulnerabilities',
        backstory='You are meticulous. You ensure that the Playwright scripts are not just working, but optimized and follow all industry standards for automation.',
        llm=llm,
        verbose=True
    )
    
    return {
        "jira_fetcher": jira_fetcher,
        "test_case_generator": test_case_generator,
        "playwright_generator": playwright_generator,
        "code_reviewer": code_reviewer
    }
