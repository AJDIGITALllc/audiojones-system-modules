# Data Intelligence Module — Canvas Version

This canvas defines the **Data Intelligence Module** for Audio Jones / AJ DIGITAL LLC.  
It is the analytics backbone: it receives events from marketing, delivery, billing, and AI, then standardizes them into tables for reporting and optimization.

---

## 1. Repo Details
- **Repo:** `data-intelligence-module`
- **Parent Repo:** `audiojones-system-modules`
- **Entity:** AJ DIGITAL LLC
- **Owner:** Audio Jones (Tyrone Alexander Nelms)
- **Email:** dev@audiojones.com
- **Version:** 1.0.0
- **Purpose:** Centralize all operational and marketing data into a queryable, dashboard-friendly shape.

---

## 2. Folder Structure
```text
data-intelligence-module/
├── README.md
├── CHANGELOG.md
├── VERSION.md
├── /docs
│   ├── architecture.md
│   ├── data-model.md
│   ├── integrations.md
│   └── maintenance.md
├── /schemas
│   ├── contacts.json
│   ├── leads.json
│   ├── subscriptions.json
│   ├── revenue.json
│   └── automation-events.json
├── /automation
│   ├── n8n-nightly-etl.md
│   ├── sheets-pipeline.md
│   └── dashboards.md
├── /scripts
│   ├── etl_run.py
│   └── export_to_sheets.py
└── /.specify
    ├── specify.yaml
    └── /specs
        └── data-intelligence.md
```

---

## 3. PowerShell Scaffold
```powershell
mkdir data-intelligence-module
cd data-intelligence-module
mkdir docs, schemas, automation, scripts, .specify
mkdir .specify\specs
ni README.md -ItemType File
ni CHANGELOG.md -ItemType File
ni VERSION.md -ItemType File
ni docs\architecture.md -ItemType File
ni docs\data-model.md -ItemType File
ni docs\integrations.md -ItemType File
ni docs\maintenance.md -ItemType File
ni schemas\contacts.json -ItemType File
ni schemas\leads.json -ItemType File
ni schemas\subscriptions.json -ItemType File
ni schemas\revenue.json -ItemType File
ni schemas\automation-events.json -ItemType File
ni automation\n8n-nightly-etl.md -ItemType File
ni automation\sheets-pipeline.md -ItemType File
ni automation\dashboards.md -ItemType File
ni scripts\etl_run.py -ItemType File
ni scripts\export_to_sheets.py -ItemType File
ni .specify\specify.yaml -ItemType File
ni .specify\specs\data-intelligence.md -ItemType File
```

---

## 4. README.md
```markdown
# Data Intelligence Module
Central analytics layer for Audio Jones. Receives data from marketing, delivery, billing, and AI to power dashboards and optimization.
```

**VERSION.md**
```markdown
v1.0.0
```

**CHANGELOG.md**
```markdown
# Changelog
## v1.0.0 – Initial Release
- Added data model definitions (contacts, leads, subscriptions, revenue, events)
- Added nightly ETL automation
- Added dashboard config stubs
```

---

## 5. Data Schemas

### 5.1 `/schemas/contacts.json`
```json
{
  "table": "contacts",
  "columns": [
    {"name": "id", "type": "string", "primary_key": true},
    {"name": "email", "type": "string"},
    {"name": "first_name", "type": "string"},
    {"name": "last_name", "type": "string"},
    {"name": "source", "type": "string"},
    {"name": "created_at", "type": "datetime"}
  ]
}
```

### 5.2 `/schemas/leads.json`
```json
{
  "table": "leads",
  "columns": [
    {"name": "id", "type": "string"},
    {"name": "contact_id", "type": "string"},
    {"name": "campaign", "type": "string"},
    {"name": "utm_source", "type": "string"},
    {"name": "utm_medium", "type": "string"},
    {"name": "created_at", "type": "datetime"}
  ]
}
```

### 5.3 `/schemas/subscriptions.json`
```json
{
  "table": "subscriptions",
  "columns": [
    {"name": "id", "type": "string"},
    {"name": "client_id", "type": "string"},
    {"name": "offer_id", "type": "string"},
    {"name": "provider", "type": "string"},
    {"name": "status", "type": "string"},
    {"name": "started_at", "type": "datetime"},
    {"name": "renewal_at", "type": "datetime"}
  ]
}
```

### 5.4 `/schemas/revenue.json`
```json
{
  "table": "revenue",
  "columns": [
    {"name": "id", "type": "string"},
    {"name": "source", "type": "string"},
    {"name": "offer_id", "type": "string"},
    {"name": "amount", "type": "number"},
    {"name": "currency", "type": "string", "default": "USD"},
    {"name": "paid_at", "type": "datetime"}
  ]
}
```

### 5.5 `/schemas/automation-events.json`
```json
{
  "table": "automation_events",
  "columns": [
    {"name": "id", "type": "string"},
    {"name": "source", "type": "string"},
    {"name": "event_type", "type": "string"},
    {"name": "payload", "type": "json"},
    {"name": "created_at", "type": "datetime"}
  ]
}
```

---

## 6. `/automation/n8n-nightly-etl.md`
```markdown
# n8n Nightly ETL

1. Schedule: daily at 2am EST
2. Fetch data from Whop, Stripe, MailerLite
3. Normalize to schema in /schemas/
4. Write to Google Sheets or DB
5. Notify Slack on success/failure
```

---

## 7. `/scripts/etl_run.py`
```python
"""etl_run.py — run nightly ETL for Data Intelligence"""
import datetime
print("[Data Intelligence] ETL run started", datetime.datetime.utcnow().isoformat())
# TODO: add real API pulls here
print("[Data Intelligence] ETL run complete")
```

---

## 8. `.specify/specify.yaml`
```yaml
version: 1
project:
  name: data-intelligence-module
  root: .
specs:
  paths:
    - .specify/specs
  includes:
    - "**/*.md"
outputs:
  dir: .specify/.out
```

---

## 9. Integrations (`/docs/integrations.md`)
```markdown
# Integrations
- Marketing Automation → writes leads and campaign events
- Client Delivery → writes fulfillment and renewal data
- Billing & Payments → writes transactions to revenue table
- AI Optimization → reads KPIs and writes recommendations
```

---

**Maintainer:**  
AJ DIGITAL LLC (Audio Jones)  
`dev@audiojones.com`  
_Last updated: 2025-11-04_

