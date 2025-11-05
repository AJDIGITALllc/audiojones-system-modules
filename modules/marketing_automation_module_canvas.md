# Marketing Automation Module — Canvas Version

This canvas defines the **Marketing Automation Module** for the Audio Jones / AJ DIGITAL LLC ecosystem.  
It connects lead capture, nurture, reactivation, and offer delivery across MailerLite, n8n, Whop, and Data Intelligence.

---

## 1. Repo Details
- **Repo:** `marketing-automation-module`
- **Parent Repo:** `audiojones-system-modules`
- **Entity:** AJ DIGITAL LLC
- **Owner:** Audio Jones (Tyrone Alexander Nelms)
- **Email:** dev@audiojones.com
- **Version:** 1.0.0
- **Purpose:** Centralize all marketing automations (lead → list → sequence → offer → reactivation) with clean handoff to Delivery and Data Intelligence.

---

## 2. Folder Structure
```text
marketing-automation-module/
├── README.md
├── CHANGELOG.md
├── VERSION.md
├── /docs
│   ├── overview.md
│   ├── lead-capture.md
│   ├── nurture-and-reactivation.md
│   └── kpi-and-reporting.md
├── /automation
│   ├── n8n-marketing-routes.md
│   ├── mailerlite-sequences.md
│   └── webhooks.md
├── /schemas
│   ├── list-mapping.json
│   ├── sequences.yml
│   └── offer-routing.yml
├── /scripts
│   ├── sync_mailing_lists.py
│   └── export_campaign_metrics.py
└── /.specify
    ├── specify.yaml
    └── /specs
        └── marketing-automation.md
```

---

## 3. PowerShell Scaffold
```powershell
mkdir marketing-automation-module
cd marketing-automation-module
mkdir docs, automation, schemas, scripts, .specify
mkdir .specify\specs
ni README.md -ItemType File
ni CHANGELOG.md -ItemType File
ni VERSION.md -ItemType File
ni docs\overview.md -ItemType File
ni docs\lead-capture.md -ItemType File
ni docs\nurture-and-reactivation.md -ItemType File
ni docs\kpi-and-reporting.md -ItemType File
ni automation\n8n-marketing-routes.md -ItemType File
ni automation\mailerlite-sequences.md -ItemType File
ni automation\webhooks.md -ItemType File
ni schemas\list-mapping.json -ItemType File
ni schemas\sequences.yml -ItemType File
ni schemas\offer-routing.yml -ItemType File
ni scripts\sync_mailing_lists.py -ItemType File
ni scripts\export_campaign_metrics.py -ItemType File
ni .specify\specify.yaml -ItemType File
ni .specify\specs\marketing-automation.md -ItemType File
```

---

## 4. README.md
```markdown
# Marketing Automation Module
Lead capture, nurture, and reactivation for Audio Jones — integrated with MailerLite, n8n, Whop, and Data Intelligence.
```

**VERSION.md**
```markdown
v1.0.0
```

**CHANGELOG.md**
```markdown
# Changelog
## v1.0.0 – Initial Release
- Added lead capture, nurture, and reactivation docs
- Added n8n + MailerLite automation maps
- Added schema for list/sequence mapping
```

---

## 5. `/schemas/list-mapping.json`
```json
{
  "lists": [
    {
      "id": "ajd_leads_main",
      "provider": "mailerlite",
      "description": "Primary marketing list for Audio Jones",
      "source": ["landing-pages", "podcast-content", "artist-hub"]
    },
    {
      "id": "ajd_clients",
      "provider": "mailerlite",
      "description": "Paying clients pulled from Whop/Stripe",
      "source": ["billing-and-payments-repo"]
    }
  ]
}
```

---

## 6. `/schemas/sequences.yml`
```yaml
sequences:
  - id: lead_welcome
    provider: mailerlite
    steps:
      - send: "welcome-to-audio-jones"
      - wait: "1d"
      - send: "ajd-service-spectrum"
  - id: client_activation
    provider: mailerlite
    steps:
      - send: "client-onboarding"
      - trigger: "n8n:client-delivery-start"
  - id: reactivation_30d
    provider: mailerlite
    steps:
      - send: "we-miss-you"
      - send: "new-offers"
```

---

## 7. `/automation/n8n-marketing-routes.md`
```markdown
# n8n Marketing Routes

1. Trigger: Form/Landing Page submission
2. Detect source campaign (UTM or page path)
3. Add contact to proper MailerLite list (see schemas/list-mapping.json)
4. If offer purchased → send to Client Delivery module
5. Log to Data Intelligence → `marketing_events`
```

---

## 8. `/automation/mailerlite-sequences.md`
```markdown
# MailerLite Sequences

| Sequence ID | Purpose | Trigger |
|-------------|---------|---------|
| lead_welcome | Warm up new leads | form submit |
| client_activation | Onboard new paying clients | webhook from billing |
| reactivation_30d | Winback inactive subscribers | last seen > 30 days |
```

---

## 9. `/automation/webhooks.md`
```markdown
# Webhooks

- `/api/lead-intake` → n8n marketing routes
- `/api/purchase-created` → add to ajd_clients list
- `/api/newsletter-subscribe` → add to ajd_leads_main list
```

---

## 10. `/docs/kpi-and-reporting.md`
```markdown
# KPI & Reporting

- Lead → client conversion rate
- Email open/click rate per sequence
- Reactivation success rate
- Source → revenue attribution (via Data Intelligence)
```

---

## 11. `.specify/specify.yaml`
```yaml
version: 1
project:
  name: marketing-automation-module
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

## 12. Integration Notes
```markdown
# Integration Notes
- Pulls brand tone from `audiojones-brand-repo`
- Writes events to `data-intelligence-module`
- Triggers onboarding in `client-delivery-module`
- Can send billing confirmations to `billing-and-payments-repo`
```

---

**Maintainer:**  
AJ DIGITAL LLC (Audio Jones)  
`dev@audiojones.com`  
_Last updated: 2025-11-04_

