from crewai.tools import BaseTool
from atlassian import Jira
import os
import json

class JiraFetcherTool(BaseTool):
    name: str = "Jira Issue Fetcher"
    description: str = "Fetches the summary, description, and acceptance criteria of a Jira issue given its key."

    def _run(self, issue_key: str) -> str:
        print(f"--- Calling JiraFetcherTool for issue: {issue_key} ---")
        url = os.getenv("JIRA_URL")
        username = os.getenv("JIRA_USERNAME")
        password = os.getenv("JIRA_API_TOKEN")

        if not all([url, username, password]):
            return "Error: Jira credentials (JIRA_URL, JIRA_USERNAME, JIRA_API_TOKEN) not found in environment variables."

        try:
            jira = Jira(
                url=url,
                username=username,
                password=password,
                cloud=True
            )
            issue = jira.issue(issue_key)
            
            if not issue:
                return f"Error: Issue {issue_key} not found or inaccessible."

            fields = issue.get('fields', {})
            summary = fields.get('summary', 'No summary provided')
            raw_description = fields.get('description', '')
            
            # Acceptance Criteria is often a custom field. 
            # We'll check for common names or just assume it's in the description.
            acceptance_criteria = "Refer to description"
            for field_key, field_value in fields.items():
                if "Acceptance Criteria" in str(field_key) or "AcceptanceCriteria" in str(field_key):
                    acceptance_criteria = field_value
                    break

            # If description is ADF (dict), flatten it to text
            description = self._parse_adf(raw_description) if isinstance(raw_description, dict) else str(raw_description)
            
            output = f"JIRA FETCH SUCCESSFUL\n"
            output += f"Key: {issue_key}\n"
            output += f"Summary: {summary}\n"
            output += f"Description: {description}\n"
            output += f"Acceptance Criteria: {acceptance_criteria}\n"
            
            print(f"--- JiraFetcherTool Success ---")
            return output
        except Exception as e:
            print(f"--- JiraFetcherTool Error: {str(e)} ---")
            return f"Error fetching Jira issue {issue_key}: {str(e)}"

    def _parse_adf(self, adf):
        """Simple recursive parser to extract text from Atlassian Document Format (ADF)."""
        text_parts = []
        
        def traverse(node):
            if isinstance(node, dict):
                if node.get('type') == 'text':
                    text_parts.append(node.get('text', ''))
                for child in node.values():
                    traverse(child)
            elif isinstance(node, list):
                for item in node:
                    traverse(item)
                    
        traverse(adf)
        return " ".join(text_parts)
