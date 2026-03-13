from datetime import datetime, timedelta
from bot.risk_calculator import RiskCalculator

class TicketCreator:
    def __init__(self, jira_client):
        self.jira = jira_client
        self.calculator = RiskCalculator()

    def create_risk_ticket(self, risk):
        evaluated = self.calculator.evaluate_risk(risk)
        due_date = (datetime.now() + timedelta(days=evaluated['sla_days'])).strftime('%Y-%m-%d')
        summary = '[' + evaluated['risk_rating'].upper() + '] ' + risk['title']
        controls = evaluated['framework_controls']
        description = (
            'Risk ID: ' + evaluated['risk_id'] + '\n' +
            'Category: ' + evaluated['category'] + '\n' +
            'Risk Rating: ' + evaluated['risk_rating'] + '\n' +
            'Risk Score: ' + str(evaluated['risk_score']) + '/25\n' +
            'Likelihood: ' + str(evaluated['likelihood']) + '/5 (' + evaluated['likelihood_label'] + ')\n' +
            'Impact: ' + str(evaluated['impact']) + '/5 (' + evaluated['impact_label'] + ')\n' +
            'Description: ' + risk['description'] + '\n' +
            'NIST CSF: ' + controls.get('nist_csf', 'N/A') + '\n' +
            'SOC 2: ' + controls.get('soc2', 'N/A') + '\n' +
            'ISO 27001: ' + controls.get('iso_27001', 'N/A') + '\n' +
            'Owner: ' + evaluated['owner'] + '\n' +
            'SLA: ' + str(evaluated['sla_days']) + ' days (Due: ' + due_date + ')'
        )
        labels = [
            evaluated['risk_rating'].lower(),
            evaluated['category'].lower().replace(' ', '-'),
            'grc-bot',
            'risk-register'
        ]
        ticket = self.jira.create_issue(
            summary=summary,
            description=description,
            issue_type='Risk',
            priority=evaluated['priority'],
            labels=labels,
            due_date=due_date
        )
        return {'ticket': ticket, 'evaluated_risk': evaluated}

    def create_all_tickets(self, risks):
        results = []
        print('Creating risk tickets...')
        print('=' * 60)
        for risk in risks:
            result = self.create_risk_ticket(risk)
            ticket_key = result['ticket']['key']
            rating = result['evaluated_risk']['risk_rating']
            print('Created ' + ticket_key + ' [' + rating + '] - ' + risk['title'])
            results.append(result)
        print('Created ' + str(len(results)) + ' tickets successfully')
        return results
