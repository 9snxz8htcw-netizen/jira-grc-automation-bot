"""
SLA Monitor
Detects SLA breaches and near-breaches on risk tickets
Generates alerts for overdue and at-risk items
"""
from datetime import datetime, timedelta
from bot.risk_calculator import RiskCalculator


class SLAMonitor:
    def __init__(self, jira_client):
        self.jira = jira_client
        self.calculator = RiskCalculator()

    def check_sla_status(self, risk):
        evaluated = self.calculator.evaluate_risk(risk)
        created = datetime.fromisoformat(risk["created"])
        due_date = datetime.fromisoformat(risk["due_date"])
        now = datetime.now()
        days_open = (now - created).days
        days_until_due = (due_date - now).days
        sla_days = evaluated["sla_days"]
        days_elapsed_pct = (days_open / sla_days) * 100 if sla_days > 0 else 100

        if days_until_due < 0:
            status = "BREACHED"
            days_overdue = abs(days_until_due)
            message = f"SLA BREACHED by {days_overdue} days"
        elif days_until_due <= 7:
            status = "AT_RISK"
            message = f"SLA at risk - {days_until_due} days remaining"
        elif days_elapsed_pct >= 75:
            status = "WARNING"
            message = f"75% of SLA elapsed - {days_until_due} days remaining"
        else:
            status = "ON_TRACK"
            message = f"On track - {days_until_due} days remaining"

        return {
            "risk_id": risk["id"],
            "title": risk["title"],
            "owner": risk["owner"],
            "risk_rating": evaluated["risk_rating"],
            "sla_days": sla_days,
            "days_open": days_open,
            "days_until_due": days_until_due,
            "sla_status": status,
            "message": message,
            "due_date": risk["due_date"]
        }

    def get_breached_items(self, risks):
        return [
            self.check_sla_status(r) for r in risks
            if self.check_sla_status(r)["sla_status"] == "BREACHED"
        ]

    def get_at_risk_items(self, risks):
        return [
            self.check_sla_status(r) for r in risks
            if self.check_sla_status(r)["sla_status"] in ["AT_RISK", "WARNING"]
        ]

    def generate_sla_report(self, risks):
        all_statuses = [self.check_sla_status(r) for r in risks]
        breached = [s for s in all_statuses if s["sla_status"] == "BREACHED"]
        at_risk = [s for s in all_statuses if s["sla_status"] == "AT_RISK"]
        warning = [s for s in all_statuses if s["sla_status"] == "WARNING"]
        on_track = [s for s in all_statuses if s["sla_status"] == "ON_TRACK"]

        print("SLA Status Report")
        print("=" * 60)
        print(f"Total Risks:  {len(all_statuses)}")
        print(f"Breached:     {len(breached)}")
        print(f"At Risk:      {len(at_risk)}")
        print(f"Warning:      {len(warning)}")
        print(f"On Track:     {len(on_track)}")
        print()

        if breached:
            print("BREACHED ITEMS:")
            for item in breached:
                print(f"  {item['risk_id']} [{item['risk_rating']}] - {item['title']}")
                print(f"    Owner: {item['owner']}")
                print(f"    {item['message']}")
                print()

        if at_risk:
            print("AT RISK ITEMS:")
            for item in at_risk:
                print(f"  {item['risk_id']} [{item['risk_rating']}] - {item['title']}")
                print(f"    Owner: {item['owner']}")
                print(f"    {item['message']}")
                print()

        return {
            "total": len(all_statuses),
            "breached": breached,
            "at_risk": at_risk,
            "warning": warning,
            "on_track": on_track
        }


if __name__ == "__main__":
    from mock.jira_client import MockJiraClient
    from mock.sample_data import SAMPLE_RISKS
    jira = MockJiraClient()
    monitor = SLAMonitor(jira)
    monitor.generate_sla_report(SAMPLE_RISKS)
