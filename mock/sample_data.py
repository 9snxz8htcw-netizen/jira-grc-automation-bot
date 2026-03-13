"""
Sample Risk Register Data
Simulates a SaaS organization GRC risk register
Framework: NIST CSF 2.0 + SOC 2 + ISO 27001 hybrid
"""
from datetime import datetime, timedelta

SAMPLE_RISKS = [
    {
        "id": "RISK-001",
        "title": "Unencrypted S3 buckets in production",
        "description": "Several S3 buckets lack server-side encryption exposing sensitive customer data",
        "category": "Cloud Security",
        "likelihood": 4,
        "impact": 5,
        "owner": "cloud-team@company.com",
        "status": "Open",
        "created": (datetime.now() - timedelta(days=45)).isoformat(),
        "due_date": (datetime.now() - timedelta(days=5)).isoformat(),
        "framework_controls": ["SC-28", "CC6.1", "A.10.1.1"]
    },
    {
        "id": "RISK-002",
        "title": "MFA not enforced for privileged accounts",
        "description": "Admin accounts lack MFA enforcement increasing account takeover risk",
        "category": "Identity and Access Management",
        "likelihood": 3,
        "impact": 5,
        "owner": "iam-team@company.com",
        "status": "In Progress",
        "created": (datetime.now() - timedelta(days=30)).isoformat(),
        "due_date": (datetime.now() + timedelta(days=15)).isoformat(),
        "framework_controls": ["IA-2", "CC6.1", "A.9.4.2"]
    },
    {
        "id": "RISK-003",
        "title": "Third party vendor missing SOC 2 report",
        "description": "Critical data processor has not provided current SOC 2 Type II report",
        "category": "Vendor Risk",
        "likelihood": 3,
        "impact": 4,
        "owner": "vendor-risk@company.com",
        "status": "Open",
        "created": (datetime.now() - timedelta(days=20)).isoformat(),
        "due_date": (datetime.now() + timedelta(days=10)).isoformat(),
        "framework_controls": ["SA-9", "CC9.2", "A.15.1.1"]
    },
    {
        "id": "RISK-004",
        "title": "Critical patches unpatched beyond 30 day SLA",
        "description": "Critical security patches not applied within SLA on 12 production systems",
        "category": "Vulnerability Management",
        "likelihood": 4,
        "impact": 4,
        "owner": "infra-team@company.com",
        "status": "Open",
        "created": (datetime.now() - timedelta(days=10)).isoformat(),
        "due_date": (datetime.now() - timedelta(days=2)).isoformat(),
        "framework_controls": ["SI-2", "CC7.1", "A.12.6.1"]
    },
    {
        "id": "RISK-005",
        "title": "Insufficient logging on payment systems",
        "description": "Payment processing systems lack audit logging required for compliance",
        "category": "Audit and Logging",
        "likelihood": 2,
        "impact": 5,
        "owner": "security-team@company.com",
        "status": "Open",
        "created": (datetime.now() - timedelta(days=60)).isoformat(),
        "due_date": (datetime.now() + timedelta(days=30)).isoformat(),
        "framework_controls": ["AU-2", "CC7.2", "A.12.4.1"]
    },
    {
        "id": "RISK-006",
        "title": "Customer PII stored without data retention policy",
        "description": "Customer personally identifiable information retained beyond business need",
        "category": "Data Protection",
        "likelihood": 3,
        "impact": 5,
        "owner": "privacy-team@company.com",
        "status": "Open",
        "created": (datetime.now() - timedelta(days=15)).isoformat(),
        "due_date": (datetime.now() + timedelta(days=45)).isoformat(),
        "framework_controls": ["MP-6", "CC6.5", "A.8.3.1"]
    },
    {
        "id": "RISK-007",
        "title": "Incident response plan not tested in 12 months",
        "description": "IR plan has not been exercised or tabletop tested within required annual window",
        "category": "Incident Response",
        "likelihood": 2,
        "impact": 4,
        "owner": "security-team@company.com",
        "status": "Open",
        "created": (datetime.now() - timedelta(days=5)).isoformat(),
        "due_date": (datetime.now() + timedelta(days=60)).isoformat(),
        "framework_controls": ["IR-3", "CC7.3", "A.16.1.1"]
    }
]

RISK_CATEGORIES = [
    "Cloud Security",
    "Identity and Access Management",
    "Vendor Risk",
    "Vulnerability Management",
    "Audit and Logging",
    "Data Protection",
    "Incident Response"
]

SLA_THRESHOLDS = {
    "Critical": 7,
    "High": 30,
    "Medium": 60,
    "Low": 90
}

FRAMEWORK_MAPPING = {
    "Cloud Security": {
        "nist_csf": "PR.DS, PR.IP",
        "soc2": "CC6.1, CC6.6",
        "iso_27001": "A.10.1.1, A.13.1.1"
    },
    "Identity and Access Management": {
        "nist_csf": "PR.AC, PR.DS",
        "soc2": "CC6.1, CC6.2, CC6.3",
        "iso_27001": "A.9.1.1, A.9.2.1, A.9.4.1"
    },
    "Vendor Risk": {
        "nist_csf": "ID.SC, GV.SC",
        "soc2": "CC9.1, CC9.2",
        "iso_27001": "A.15.1.1, A.15.2.1"
    },
    "Vulnerability Management": {
        "nist_csf": "DE.CM, RS.MI",
        "soc2": "CC7.1, CC7.2",
        "iso_27001": "A.12.6.1, A.16.1.3"
    },
    "Audit and Logging": {
        "nist_csf": "DE.CM, DE.AE",
        "soc2": "CC7.2, CC7.3",
        "iso_27001": "A.12.4.1, A.12.4.3"
    },
    "Data Protection": {
        "nist_csf": "PR.DS, PR.IP",
        "soc2": "CC6.5, P4.1, P4.2",
        "iso_27001": "A.8.2.1, A.8.3.1, A.18.1.4"
    },
    "Incident Response": {
        "nist_csf": "RS.RP, RS.CO, RC.RP",
        "soc2": "CC7.3, CC7.4, CC7.5",
        "iso_27001": "A.16.1.1, A.16.1.5, A.16.1.6"
    }
}
