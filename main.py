"""
Jira GRC Automation Bot
Main entry point - runs all automation modules
"""
from mock.jira_client import MockJiraClient
from mock.sample_data import SAMPLE_RISKS
from bot.risk_calculator import RiskCalculator
from bot.ticket_creator import TicketCreator
from bot.sla_monitor import SLAMonitor
from bot.metrics_dashboard import MetricsDashboard


def run_bot():
    print()
    print("=" * 60)
    print("  JIRA GRC AUTOMATION BOT")
    print("  SaaS Risk Register Automation")
    print("=" * 60)

    jira = MockJiraClient()
    calculator = RiskCalculator()
    creator = TicketCreator(jira)
    monitor = SLAMonitor(jira)
    dashboard = MetricsDashboard(jira)

    print()
    print("STEP 1: Calculating Risk Ratings")
    print("-" * 40)
    results = calculator.evaluate_all(SAMPLE_RISKS)
    for r in results:
        print(f"  {r['risk_id']} | {r['risk_rating']:8} | Score: {r['risk_score']:2}/25 | {r['title']}")

    print()
    print("STEP 2: Creating Jira Tickets")
    print("-" * 40)
    creator.create_all_tickets(SAMPLE_RISKS)

    print()
    print("STEP 3: SLA Monitoring")
    print("-" * 40)
    monitor.generate_sla_report(SAMPLE_RISKS)

    print()
    print("STEP 4: Metrics Dashboard")
    print("-" * 40)
    dashboard.print_dashboard(SAMPLE_RISKS)

    print()
    print("Bot run complete.")
    print("=" * 60)


if __name__ == "__main__":
    run_bot()
