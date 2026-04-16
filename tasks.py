from crewai import Task

def create_tasks(agents, issue_key):
    """Creates the tasks for the agents with the specific issue key."""
    
    # Task 1: Fetch Jira Details
    fetch_jira_task = Task(
        description=f'Fetch the user story details for the Jira issue: {issue_key}',
        expected_output='A structured summary of the user story including description and acceptance criteria.',
        agent=agents['jira_fetcher']
    )

    # Task 2: Generate Test Cases
    generate_test_cases_task = Task(
        description='Generate comprehensive BDD Gherkin test cases based on the fetched Jira details. Include positive, negative, and edge cases.',
        expected_output='A markdown formatted list of BDD test cases in Gherkin syntax.',
        agent=agents['test_case_generator'],
        context=[fetch_jira_task]
    )

    # Task 3: Generate Playwright Scripts
    generate_playwright_script_task = Task(
        description='Convert the generated Gherkin test cases into a standalone Playwright TypeScript test file. Use Page Object Model concepts where logical.',
        expected_output='A complete, ready-to-run Playwright TypeScript file (.spec.ts).',
        agent=agents['playwright_generator'],
        context=[generate_test_cases_task]
    )

    # Task 4: Code Review
    code_review_task = Task(
        description='Review the generated Playwright script for best practices, performance, and correctness. Provide an optimized version of the code.',
        expected_output='A final, optimized Playwright TypeScript script and a brief summary of the changes made.',
        agent=agents['code_reviewer'],
        context=[generate_playwright_script_task]
    )
    
    return [fetch_jira_task, generate_test_cases_task, generate_playwright_script_task, code_review_task]
