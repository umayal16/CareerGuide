from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class RoleTemplate:
    technical_skills: list[str]
    soft_skills: list[str]
    projects: list[tuple[str, str, list[str]]]
    certifications: list[tuple[str, str]]
    interview_topics: list[str]


ROLE_TEMPLATES: dict[str, RoleTemplate] = {
    "data scientist": RoleTemplate(
        technical_skills=[
            "Python",
            "Statistics",
            "SQL",
            "Machine Learning",
            "Data Visualization",
            "Experiment Design",
            "Model Evaluation",
            "Feature Engineering",
        ],
        soft_skills=[
            "Analytical storytelling",
            "Business problem framing",
            "Stakeholder communication",
            "Curiosity",
            "Documentation",
        ],
        projects=[
            (
                "Customer Churn Prediction",
                "Build an end-to-end churn model with feature engineering, metrics, and business recommendations.",
                ["Python", "Machine Learning", "Model Evaluation"],
            ),
            (
                "A/B Test Analysis Dashboard",
                "Analyze experiment results and communicate statistical significance through a dashboard.",
                ["Statistics", "SQL", "Data Visualization"],
            ),
        ],
        certifications=[
            ("Google Advanced Data Analytics", "Google/Coursera"),
            ("Azure Data Scientist Associate", "Microsoft"),
        ],
        interview_topics=["statistics", "ML algorithms", "SQL windows", "case studies"],
    ),
    "software engineer": RoleTemplate(
        technical_skills=[
            "Data Structures",
            "Algorithms",
            "JavaScript or TypeScript",
            "Backend APIs",
            "Databases",
            "Git",
            "Testing",
            "System Design Basics",
        ],
        soft_skills=[
            "Problem decomposition",
            "Code review communication",
            "Ownership",
            "Collaboration",
            "Debugging discipline",
        ],
        projects=[
            (
                "Full-Stack Task Manager",
                "Create a tested CRUD product with authentication, API validation, and deployment notes.",
                ["Backend APIs", "Databases", "Testing"],
            ),
            (
                "Realtime Collaboration Board",
                "Implement websocket-based updates with resilient client state handling.",
                ["JavaScript or TypeScript", "System Design Basics", "Git"],
            ),
        ],
        certifications=[
            ("Meta Back-End Developer Professional Certificate", "Meta/Coursera"),
            ("AWS Certified Cloud Practitioner", "AWS"),
        ],
        interview_topics=["DSA", "API design", "database modeling", "debugging"],
    ),
    "ai engineer": RoleTemplate(
        technical_skills=[
            "Python",
            "Machine Learning",
            "Deep Learning",
            "LLM APIs",
            "Vector Databases",
            "MLOps",
            "Prompt Engineering",
            "Responsible AI",
        ],
        soft_skills=[
            "Experiment planning",
            "Research translation",
            "Product thinking",
            "Risk communication",
            "Technical writing",
        ],
        projects=[
            (
                "Retrieval-Augmented Campus Assistant",
                "Build a RAG chatbot over university documents with evaluation and guardrails.",
                ["LLM APIs", "Vector Databases", "Prompt Engineering"],
            ),
            (
                "Model Monitoring Pipeline",
                "Track model quality, latency, and drift for an inference service.",
                ["MLOps", "Python", "Responsible AI"],
            ),
        ],
        certifications=[
            ("Deep Learning Specialization", "DeepLearning.AI"),
            ("Google Professional Machine Learning Engineer", "Google Cloud"),
        ],
        interview_topics=["ML fundamentals", "LLM architecture", "RAG evaluation", "MLOps"],
    ),
    "data analyst": RoleTemplate(
        technical_skills=[
            "SQL",
            "Spreadsheet Modeling",
            "Python or R",
            "Business Intelligence",
            "Data Cleaning",
            "Dashboard Design",
            "Statistics",
            "KPI Definition",
        ],
        soft_skills=[
            "Business communication",
            "Attention to detail",
            "Requirement gathering",
            "Presentation",
            "Prioritization",
        ],
        projects=[
            (
                "Executive Sales Dashboard",
                "Create KPI dashboards with drill-downs, data quality checks, and executive insights.",
                ["SQL", "Business Intelligence", "Dashboard Design"],
            ),
            (
                "Cohort Retention Analysis",
                "Analyze customer cohorts and recommend retention initiatives.",
                ["Statistics", "Python or R", "KPI Definition"],
            ),
        ],
        certifications=[
            ("Google Data Analytics Professional Certificate", "Google/Coursera"),
            ("PL-300 Power BI Data Analyst", "Microsoft"),
        ],
        interview_topics=["SQL", "dashboard critique", "business metrics", "case analysis"],
    ),
    "cybersecurity analyst": RoleTemplate(
        technical_skills=[
            "Networking",
            "Linux",
            "Security Operations",
            "SIEM Tools",
            "Threat Intelligence",
            "Incident Response",
            "Vulnerability Management",
            "Python Scripting",
        ],
        soft_skills=[
            "Calm incident communication",
            "Ethical judgment",
            "Pattern recognition",
            "Documentation",
            "Cross-team coordination",
        ],
        projects=[
            (
                "Home SOC Lab",
                "Configure log ingestion, detection rules, and incident notes for simulated attacks.",
                ["SIEM Tools", "Security Operations", "Incident Response"],
            ),
            (
                "Vulnerability Triage Report",
                "Scan a test environment and prioritize remediation by exploitability and impact.",
                ["Vulnerability Management", "Networking", "Linux"],
            ),
        ],
        certifications=[
            ("CompTIA Security+", "CompTIA"),
            ("Certified in Cybersecurity", "ISC2"),
        ],
        interview_topics=["networking", "SOC workflows", "incident response", "risk triage"],
    ),
    "product manager": RoleTemplate(
        technical_skills=[
            "Product Strategy",
            "User Research",
            "Roadmapping",
            "Analytics",
            "Experimentation",
            "Wireframing",
            "Agile Delivery",
            "Market Research",
        ],
        soft_skills=[
            "Influence without authority",
            "Prioritization",
            "Customer empathy",
            "Executive communication",
            "Decision making",
        ],
        projects=[
            (
                "Product Requirements Portfolio",
                "Write PRDs, success metrics, launch risks, and roadmap tradeoffs for a real product idea.",
                ["Product Strategy", "Roadmapping", "Analytics"],
            ),
            (
                "User Research Sprint",
                "Conduct interviews, synthesize pain points, and propose an MVP with measurable outcomes.",
                ["User Research", "Wireframing", "Market Research"],
            ),
        ],
        certifications=[
            ("Digital Product Management Specialization", "University of Virginia/Coursera"),
            ("Professional Scrum Product Owner I", "Scrum.org"),
        ],
        interview_topics=["product sense", "metrics", "prioritization", "execution"],
    ),
}


def get_role_template(role: str) -> RoleTemplate:
    normalized = role.strip().lower()
    return ROLE_TEMPLATES.get(normalized, ROLE_TEMPLATES["software engineer"])


SUPPORTED_ROLES = sorted(role.title() for role in ROLE_TEMPLATES)
