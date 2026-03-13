"""
Mock Jira API Client
Simulates Jira Cloud REST API for portfolio demonstration
"""
import json
import uuid
from datetime import datetime, timedelta
from typing import Optional


class MockJiraClient:
    def __init__(self):
        self.issues = {}
        self.project_key = "GRC"
        print("Mock Jira client initialized")

    def create_issue(self, summary, description, issue_type, priority, labels=None, due_date=None):
        issue_id = f"{self.project_key}-{len(self.issues) + 1}"
        issue = {
            "id": str(uuid.uuid4()),
            "key": issue_id,
            "fields": {
                "summary": summary,
                "description": description,
                "issuetype": {"name": issue_type},
                "priority": {"name": priority},
                "status": {"name": "Open"},
                "labels": labels or [],
                "due_date": due_date,
                "created": datetime.now().isoformat(),
                "updated": datetime.now().isoformat(),
                "resolved": None
            }
        }
        self.issues[issue_id] = issue
        print(f"Created issue: {issue_id} - {summary}")
        return issue

    def get_issue(self, issue_key):
        return self.issues.get(issue_key)

    def update_issue(self, issue_key, fields):
        if issue_key in self.issues:
            self.issues[issue_key]["fields"].update(fields)
            self.issues[issue_key]["fields"]["updated"] = datetime.now().isoformat()
            print(f"Updated issue: {issue_key}")
            return self.issues[issue_key]
        return None

    def search_issues(self, jql_query):
        results = []
        for issue in self.issues.values():
            if "Open" in jql_query and issue["fields"]["status"]["name"] == "Open":
                results.append(issue)
            elif "High" in jql_query and issue["fields"]["priority"]["name"] == "High":
                results.append(issue)
            else:
                results.append(issue)
        return {"issues": results, "total": len(results)}

    def get_all_issues(self):
        return list(self.issues.values())

    def transition_issue(self, issue_key, status):
        if issue_key in self.issues:
            self.issues[issue_key]["fields"]["status"]["name"] = status
            if status == "Resolved":
                self.issues[issue_key]["fields"]["resolved"] = datetime.now().isoformat()
            print(f"Transitioned {issue_key} to {status}")
            return True
        return False
