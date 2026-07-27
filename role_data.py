JOB_ROLES = {
    "Data Scientist / Analyst (Analytics)": {
        "skills": ["Python", "R", "SQL", "Tableau", "Statistical Modeling", "Data Mining"],
        "certifications": ["Google Data Analytics", "IBM Data Science Professional"],
        "experience": "0-5 years",
        "description": "Interpreting complex data to provide insights and building predictive models.",
        "tier_weights": {
            "Product": ["Algorithm Design", "Scalability", "Large Datasets", "A/B Testing", "Deep Learning"],
            "GCC": ["Risk Modeling", "Financial Analytics", "Domain Strategy", "Supply Chain Optimization"],
            "Service": ["Client Reporting", "Dashboarding", "ETL", "Market Basket Analysis", "SLA Compliance"]
        }
    },
    "Cybersecurity Engineer (Security)": {
        "skills": ["Ethical Hacking", "SIEM", "Network Security", "Penetration Testing", "Cryptography"],
        "certifications": ["CEH", "CISSP", "CompTIA Security+"],
        "experience": "2-7 years",
        "description": "Protecting organizational data and networks from cyber threats.",
        "tier_weights": {
            "Product": ["DevSecOps", "Zero Trust", "Cloud-Native Security", "Kernel Security", "Threat Hunting"],
            "GCC": ["GRC", "Regulatory Compliance", "Data Privacy", "Enterprise Risk", "IAM"],
            "Service": ["SOC Monitoring", "Incident Response", "VAPT Services", "End-point Security", "Managed Services"]
        }
    },
    "Development (Backend / Frontend / Full Stack)": {
        "skills": ["JavaScript", "React", "Node.js", "Python", "Java", "SQL", "Git", "API Design"],
        "certifications": ["AWS Certified Developer", "Meta Front-End/Back-End Professional"],
        "experience": "0-10+ years",
        "description": "Designing, building, and maintaining scalable web applications.",
        "tier_weights": {
            "Product": ["Microservices", "Distributed Systems", "Low Latency", "System Design", "Unit Testing"],
            "GCC": ["Internal Tooling", "Legacy Modernization", "Full-stack Integration", "Security Best Practices"],
            "Service": ["Agile Sprints", "Client Features", "Framework Proficiency", "Rapid Prototyping", "Code Documentation"]
        }
    },
    "Cloud Architect / DevOps (Infrastructure)": {
        "skills": ["AWS/Azure/GCP", "Docker", "Kubernetes", "Terraform", "CI/CD", "Linux Administration"],
        "certifications": ["AWS Solutions Architect", "CKA (Certified Kubernetes Admin)"],
        "experience": "3-8 years",
        "description": "Managing cloud infrastructure and automating software deployment pipelines.",
        "tier_weights": {
            "Product": ["Multi-cloud Strategy", "Site Reliability", "IaC", "Observability", "Hybrid Cloud"],
            "GCC": ["Cost Optimization", "Global Connectivity", "Standardization", "Compliance Auditing"],
            "Service": ["Cloud Migration", "Managed Ops", "Server Maintenance", "Ticket Resolution", "Backup Recovery"]
        }
    },
    "UI/UX Designer (Product Design)": {
        "skills": ["Figma", "Adobe XD", "User Research", "Wireframing", "Prototyping", "Visual Design"],
        "certifications": ["Google UX Design Professional", "NN/g UX Certification"],
        "experience": "0-5 years",
        "description": "Enhancing user satisfaction by improving product usability.",
        "tier_weights": {
            "Product": ["User Centric Design", "Design Systems", "Usability Testing", "Interaction Design", "Motion Design"],
            "GCC": ["Enterprise Portals", "Workflow Optimization", "Consistency", "Internal Branding"],
            "Service": ["High-fidelity Mockups", "Client Presentations", "Rapid UI", "Asset Generation", "Responsive Design"]
        }
    },
    "Product Manager (Management)": {
        "skills": ["Agile/Scrum", "Product Roadmap", "Market Analysis", "Stakeholder Management", "Jira"],
        "certifications": ["PMP", "CSPO (Certified Scrum Product Owner)"],
        "experience": "5-10 years",
        "description": "Leading product strategy and overseeing the lifecycle from conception to launch.",
        "tier_weights": {
            "Product": ["Product Vision", "GTM Strategy", "Feature Prioritization", "Metrics-Driven", "User Growth"],
            "GCC": ["Business Alignment", "Internal Product", "Global Stakeholders", "Value Creation"],
            "Service": ["Requirement Gathering", "Project Delivery", "Client Management", "Scope Definition", "SOW"]
        }
    },
    "Data Engineer": {
        "skills": ["Apache Spark", "Hadoop", "ETL Pipelines", "Python", "SQL", "Data Warehousing"],
        "certifications": ["Google Professional Data Engineer", "CCP Data Engineer"],
        "experience": "2-6 years",
        "description": "Building and maintaining large-scale data processing systems.",
        "tier_weights": {
            "Product": ["Distributed Computing", "Data Lakes", "Stream Processing", "Architecture Design", "Fault Tolerance"],
            "GCC": ["Data Governance", "Master Data Management", "Financial Reporting", "Auditable Pipelines"],
            "Service": ["Data Cleansing", "Source-to-Target Mapping", "Informatica", "SQL Performance", "Batch Processing"]
        }
    },
    "Site Reliability Engineer (SRE)": {
        "skills": ["Python", "Go", "Infrastructure as Code", "Incident Management", "Monitoring"],
        "certifications": ["SRE Foundation", "Google Professional Cloud DevOps Engineer"],
        "experience": "3-7 years",
        "description": "Automating IT operations to ensure system high-availability.",
        "tier_weights": {
            "Product": ["Error Budgets", "Automation-First", "Observability", "On-call Culture", "Self-healing Systems"],
            "GCC": ["Global Uptime", "Business Continuity", "Standard Operating Procedures", "Capacity Planning"],
            "Service": ["Infrastructure Monitoring", "Alert Management", "System Health Checks", "Technical Documentation"]
        }
    },
    "Solutions Architect": {
        "skills": ["System Design", "Microservices", "Cloud Migration Strategy", "Enterprise Integration", "Risk Assessment"],
        "certifications": ["AWS Certified Solutions Architect - Professional", "TOGAF"],
        "experience": "8-12+ years",
        "description": "Translating business requirements into high-level technical designs.",
        "tier_weights": {
            "Product": ["Cloud-native Design", "Modernization", "Scalability Patterns", "Cost Effectiveness", "Reliability Architecture"],
            "GCC": ["Standardization", "Legacy Integration", "Governance Frameworks", "Technology Selection"],
            "Service": ["Presales Support", "RFP Response", "Migration Blueprint", "Implementation Roadmap"]
        }
    },
    "Systems / Network Engineer": {
        "skills": ["TCP/IP", "DNS", "Cisco Routing & Switching", "Firewall Management", "Linux/Windows Server"],
        "certifications": ["CCNA/CCNP", "CompTIA Network+", "RHCSA"],
        "experience": "1-5 years",
        "description": "Maintaining and controlling virtual networking environments.",
        "tier_weights": {
            "Product": ["SDN", "Data Center Networking", "High Bandwidth", "Infrastructure Automation", "BGP/OSPF"],
            "GCC": ["Office Connectivity", "VPN Management", "Corporate Firewalls", "Unified Communications"],
            "Service": ["Remote Support", "Network Hardware Install", "Basic Troubleshooting", "Asset Tracking"]
        }
    },
    "Technical Writer": {
        "skills": ["Documentation", "Markdown", "DITA", "API Documentation", "SDLC"],
        "certifications": ["Certified Professional Technical Communicator (CPTC)"],
        "experience": "2-5 years",
        "description": "Creating clear documentation for users, developers, and stakeholders.",
        "tier_weights": {
            "Product": ["API Docs", "Developer Portals", "Release Notes", "Content Strategy", "GitHub/GitLab Docs"],
            "GCC": ["Internal Wikis", "Policy Manuals", "Process Mapping", "Standardization"],
            "Service": ["End-User Manuals", "Client Deliverables", "Training Materials", "Marketing Support"]
        }
    },
    "IT Support / Help Desk Engineer": {
        "skills": ["Troubleshooting", "Active Directory", "Hardware Maintenance", "Customer Service", "OS Installation"],
        "certifications": ["CompTIA A+", "ITIL Foundation"],
        "experience": "0-3 years",
        "description": "Providing technical assistance and resolving hardware/software issues.",
        "tier_weights": {
            "Product": ["Technical Troubleshooting", "Remote Resolution", "Automation Scripts", "Advanced OS Support"],
            "GCC": ["Workplace Services", "Asset Management", "Global Helpdesk", "Collaboration Tools Support"],
            "Service": ["L1/L2 Support", "Ticket Volume Handling", "Escalation Procedures", "Basic Connectivity"]
        }
    }
}