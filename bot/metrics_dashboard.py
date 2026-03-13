"""
Metrics Dashboard
Generates risk register metrics and reporting
Maps to GRC program KPIs for SaaS organizations
"""
from datetime import datetime
from bot.risk_calculator import RiskCalculator


class MetricsDashboard:
    def __init__(self, jira_client):
        self.jira = jira_client
        self.calculator = RiskCalculator()

    def calculate_metrics(self, risks):
        evaluated = self.calculator.evaluate_all(risks)

        total = len(evaluated)
        by_rating = {"Critical": 0, "High": 0, "Medium": 0, "Low": 0}
        by_category = {}
        by_status = {}
        by_owner = {}

        for r in evaluated:
            by_rating[r["risk_rating"]] = by_rating.get(r["risk_rating"], 0) + 1
            by_category[r["category"]] = by_category.get(r["category"], 0) + 1

        for r in risks:
            by_status[r["status"]] = by_status.get(r["status"], 0) + 1
            by_owner[r["owner"]] = by_owner.get(r["owner"], 0) + 1

        avg_score = sum(r["risk_score"] for r in evaluated) / total if total > 0 else 0

        return {
            "total_risks": total,
            "by_rating": by_rating,
            "by_category": by_category,
            "by_status": by_status,
            "by_owner": by_owner,
            "average_risk_score": round(avg_score, 2),
            "generated_at": datetime.now().isoformat()
        }

    def print_dashboard(self, risks):
        metrics = self.calculate_metrics(risks)

        print()
        print("=" * 60)
        print("  GRC RISK REGISTER METRICS DASHBOARD")
        print(f"  Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
        print("=" * 60)

        print()
        print("RISK SUMMARY")
        print(f"  Total Risks:        {metrics['total_risks']}")
        print(f"  Average Risk Score: {metrics['average_risk_score']}/25")

        print()
        print("RISKS BY RATING")
        for rating, count in metrics["by_rating"].items():
            bar = "#" * count
            print(f"  {rating:10} {count:3}  {bar}")

        print()
        print("RISKS BY CATEGORY")
        for category, count in sorted(metrics["by_category"].items(), key=lambda x: x[1], reverse=True):
            print(f"  {category:35} {count:3}")

        print()
        print("RISKS BY STATUS")
        for status, count in metrics["by_status"].items():
            print(f"  {status:20} {count:3}")

        print()
        print("RISKS BY OWNER")
        for owner, count in sorted(metrics["by_owner"].items(), key=lambda x: x[1], reverse=True):
            print(f"  {owner:40} {count:3}")

        print()
        print("=" * 60)

        return metrics


if __name__ == "__main__":
    from mock.jira_client import MockJiraClient
    from mock.sample_data import SAMPLE_RISKS
    jira = MockJiraClient()
    dashboard = MetricsDashboard(jira)
    dashboard.print_dashboard(SAMPLE_RISKS)
