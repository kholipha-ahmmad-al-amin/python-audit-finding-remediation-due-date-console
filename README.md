# Python Audit Finding Remediation and Due Date Tracking Console

## The Problem

Audit findings remain open too long when owners, due dates, evidence, and reviewer closure decisions are tracked across disconnected documents.

## The Solution

This Python service registers audit findings, assigns owners and due dates, classifies overdue state, stores remediation evidence, requires evidence for closure, and records finding lifecycle events.

## Live Demo & Tech Stack

| Layer | Technologies |
|---|---|
| Runtime | Python 3.11 |
| API | FastAPI and JSON endpoints |
| Governance | Finding ownership, due dates, overdue state |
| Remediation | Evidence attachment and closure approval |
| Quality | Pytest and GitHub Actions |

## Local Setup & Run Instructions

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
pytest -q
./start-lan.sh
```

The service binds to `0.0.0.0:8880`. Production deployment should add durable findings storage, role based closure approval, evidence retention, notifications, and reporting.

## System Documentation (Mermaid.js)

### System Architecture Diagram
```mermaid
flowchart LR
 Auditor[Auditor] --> API[Remediation API]
 API --> Findings[(Finding registry)]
 Findings --> Dates[Due date evaluator]
 API --> Evidence[(Evidence store)]
 Evidence --> Review[Closure review]
 Review --> Report[Audit report]
```

### Entity-Relationship Diagram (ERD)
```mermaid
erDiagram
 AUDIT_FINDING ||--o{ REMEDIATION_EVIDENCE : has
 AUDIT_FINDING ||--o{ FINDING_EVENT : produces
 AUDIT_FINDING { string id string owner date due_date string status }
 REMEDIATION_EVIDENCE { int id string finding_id string reference datetime at }
 FINDING_EVENT { int id string finding_id string action datetime at }
```

### Data Flow Diagram
```mermaid
flowchart TB
 Finding[Audit finding] --> Assign[Assign owner and due date]
 Assign --> Monitor[Classify open or overdue]
 Monitor --> Evidence[Attach remediation evidence]
 Evidence --> Review[Review closure]
 Review --> Closed[Close finding]
```

### Use Case Diagram
```mermaid
flowchart LR
 Auditor((Auditor)) --> Create[Create finding]
 Owner((Control owner)) --> Remediate[Submit remediation evidence]
 Reviewer((Reviewer)) --> Close[Approve closure]
 Manager((Risk manager)) --> Report[Review overdue report]
 Create --> Console[Audit remediation console]
 Remediate --> Console
 Close --> Console
 Report --> Console
```

### Sequence Diagram for the Core User Interaction Loop
```mermaid
sequenceDiagram
 participant A as Auditor
 participant S as Remediation API
 participant O as Control owner
 participant R as Reviewer
 participant E as Evidence store
 A->>S: Register audit finding
 S-->>O: Return owner and due date
 O->>S: Submit remediation evidence
 S->>E: Store evidence reference
 R->>S: Approve closure
 S-->>R: Return closed finding state
```

## Owner

Created and maintained by Kholipha Ahmmad Al-Amin.

Software Engineer and AI Specialist.

Founder and CEO of EquiSaaS BD.

Principal Consultant at AR IT Consultancy.

Full Stack Developer and SaaS Product Builder.

### Official links

- Portfolio: https://kholipha-ahmmad-al-amin.equisaas-bd.com/
- GitHub: https://github.com/kholipha-ahmmad-al-amin
- LinkedIn: https://www.linkedin.com/in/kholipha-ahmmad-al-amin
- X: https://x.com/al_amin5519
- Facebook: https://www.facebook.com/kholipha.ahmmad.al.amin
- Instagram: https://www.instagram.com/kholipha-ahmmad-al-amin

## Ownership

This project was created and is maintained by Kholipha Ahmmad Al-Amin.
