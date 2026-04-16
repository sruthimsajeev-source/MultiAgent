from atlassian import Jira
import os
from dotenv import load_dotenv
import json

load_dotenv()

def test_jira_connection():
    url = os.getenv("JIRA_URL")
    username = os.getenv("JIRA_USERNAME")
    password = os.getenv("JIRA_API_TOKEN")
    issue_key = "IQPS-440" # Replace with your issue key

    print(f"Testing Jira connection to {url} with user {username}...")
    
    try:
        jira = Jira(
            url=url,
            username=username,
            password=password,
            cloud=True
        )
        
        print("Fetching issue...")
        issue = jira.issue(issue_key)
        
        if issue:
            print("Successfully fetched issue!")
            print(f"Summary: {issue.get('fields', {}).get('summary')}")
            # print(json.dumps(issue, indent=2))
        else:
            print("Issue not found or inaccessible.")
            
    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    test_jira_connection()
