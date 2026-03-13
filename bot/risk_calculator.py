"""
Risk Calculator
Auto-calculates risk ratings using a FAIR-inspired scoring model
Maps to NIST CSF 2.0, SOC 2, and ISO 27001 controls
"""
from mock.sample_data import SLA_THRESHOLDS, FRAMEWORK_MAPPING


class RiskCalculator:
    """
    Risk scoring matrix:
    - Likelihood: 1 (Rare) to 5 (Almost Certain)
    - Impact:     1 (Minimal) to 5 (Critical)
    - Risk Score: Likelihood x Impact (1-25)
    - Risk Rating: Critical (20-25), High (15-19), Medium (8-14), Low (1-7)
    """

    RATING_THRESHOLDS = {
        "Critical": (20, 25),
        "High": (15, 19),
        "Medium": (8, 14),
        "Low": (1, 7)
    }

    LIKELIHOOD_LABELS = {
        1: "Rare",
        2: "Unlikely",
        3: "Possible",
        4: "Likely",
        5: "Almost Certain"
    }

    IMPACT_LABELS = {
        1: "Minimal",
        2: "Minor",
        3: "Moderate",
        4: "Major",
        5: "Critical"
    }

    def calculate_risk_score(self, likelihood, impact):
        return likelihood * impact

    def calculate_risk_rating(self, score):
        for rating, (low, high) in self.RATING_THRESHOLDS.items():
            if low <= score <= high:
                return rating
        return "Low"

    def get_sla_days(self, rating):
        return SLA_THRESHOLDS.get(rating, 90)

    def get_priority(self, rating):
        priority_map = {
            "Critical": "Highest",
            "High": "High",
            "Medium": "Medium",
            "Low": "Low"
        }
        return priority_map.get(rating, "Low")

    def get_framework_controls(self, category):
        return FRAMEWORK_MAPPING.get(category, {})

    def evaluate_risk(self, risk):
        score = self.calculate_risk_score(risk["likelihood"], risk["impact"])
        rating = self.calculate_risk_rating(score)
        sla_days = self.get_sla_days(rating)
        priority = self.get_priority(rating)
        framework_controls = self.get_framework_controls(risk["category"])

        return {
            "risk_id": risk["id"],
            "title": risk["title"],
            "category": risk["category"],
            "likelihood": risk["likelihood"],
            "likelihood_label": self.LIKELIHOOD_LABELS[risk["likelihood"]],
            "impact": risk["impact"],
            "impact_label": self.IMPACT_LABELS[risk["impact"]],
            "risk_score": score,
            "risk_rating": rating,
            "priority": priority,
            "sla_days": sla_days,
            "framework_controls": framework_controls,
            "owner": risk["owner"]
        }

    def evaluate_all(self, risks):
        results = []
        for risk in risks:
            results.append(self.evaluate_risk(risk))
        return sorted(results, key=lambda x: x["risk_score"], reverse=True)


if __name__ == "__main__":
    from mock.sample_data import SAMPLE_RISKS
    calc = RiskCalculator()
    results = calc.evaluate_all(SAMPLE_RISKS)
    print("Risk Register - Calculated Ratings")
    print("=" * 60)
    for r in results:
        print(f"{r['risk_id']} | {r['risk_rating']:8} | Score: {r['risk_score']:2} | {r['title']}")
