# India RTI Toolkit — Application Drafting & Formats

A practical, open-source repository of **Right to Information (RTI) Act, 2005** application formats, appeal templates, drafting guides, and a lightweight Python CLI generator for citizens filing RTIs in India.

> **Disclaimer:** This repository provides educational and informational templates based on the Right to Information Act, 2005. It is **not legal advice**. Always verify current fee amounts, payment modes, PIO addresses, and state-specific rules with the concerned public authority or Information Commission before filing.

---

## Repository Structure

```text
india-rti-toolkit/
├── docs/
│   ├── filing-guide.md               # Online & offline filing step-by-step
│   ├── drafting-checklist.md         # Rules, word limits, and common mistakes
│   ├── exemptions-and-timelines.md   # Sections 6, 7, 8, 10, 11, 18, 19 quick guide
│   └── state-variations.md           # Central vs. State portals, fees & rules note
├── templates/
│   ├── 01-general-rti-application.md
│   ├── 02-bpl-fee-exempt-rti.md
│   ├── 03-life-and-liberty-48hr-rti.md
│   ├── 04-inspection-of-records-section-2j.md
│   ├── 05-first-appeal-section-19-1.md
│   ├── 06-second-appeal-section-19-3.md
│   ├── 07-complaint-section-18.md
│   ├── 08-third-party-or-public-interest-note.md
│   ├── 09-cover-letter-and-envelope.md
│   ├── states/
│   │   ├── maharashtra-form-a.md
│   │   ├── karnataka-form-a.md
│   │   ├── delhi-rti-application.md
│   │   ├── uttar-pradesh-rti-application.md
│   │   ├── tamil-nadu-rti-application.md
│   │   ├── kerala-rti-application.md
│   │   ├── west-bengal-rti-application.md
│   │   ├── gujarat-rti-application.md
│   │   ├── rajasthan-rti-application.md
│   │   └── andhra-pradesh-rti-application.md
│   ├── hindi/
│   │   ├── 01-general-rti-application-hi.md
│   │   ├── 02-first-appeal-section-19-1-hi.md
│   │   └── 03-bpl-fee-exempt-rti-hi.md
│   ├── regional/
│   │   ├── marathi-general-rti-application.md
│   │   ├── tamil-general-rti-application.md
│   │   └── kannada-general-rti-application.md
│   └── topic-specific/
│       ├── civic-roads-and-public-works.md
│       ├── police-and-fir-status.md
│       ├── education-and-exam-answer-sheets.md
│       ├── government-job-and-recruitment.md
│       ├── ration-card-and-welfare-schemes.md
│       ├── municipal-property-and-building-plan.md
│       ├── government-expenditure-and-tenders.md
│       └── service-matters-pension-and-epfo.md
├── examples/
│   ├── sample-road-repair-rti.md
│   └── good-vs-bad-questions.md
├── scripts/
│   └── draft_rti.py                  # Zero-dependency CLI draft generator
├── .github/
│   ├── ISSUE_TEMPLATE/new-template-request.md
│   └── PULL_REQUEST_TEMPLATE.md
├── CONTRIBUTING.md
└── LICENSE
```

---

## Quick Start

### Option 1: Copy and edit a template directly
1. Pick the template you need from `templates/` or `templates/topic-specific/`.
2. Replace every `[PLACEHOLDER]` with your actual details.
3. Review your questions against [docs/drafting-checklist.md](docs/drafting-checklist.md) and [examples/good-vs-bad-questions.md](examples/good-vs-bad-questions.md).
4. File online or by Speed Post / Registered Post using [docs/filing-guide.md](docs/filing-guide.md).

### Option 2: Use the interactive CLI generator
Requires only Python 3.8+ (no external packages):

```bash
python scripts/draft_rti.py
```

Or list available templates and generate a draft non-interactively:

```bash
python scripts/draft_rti.py --list
python scripts/draft_rti.py --template templates/01-general-rti-application.md --output my_rti.md
```

---

## Statutory Timelines at a Glance (RTI Act, 2005)

| Stage | Timeline | Reference |
| --- | --- | --- |
| Normal response from PIO/CPIO | **30 days** from receipt | Section 7(1) |
| Life or liberty of a person | **48 hours** from receipt | Proviso to Section 7(1) |
| Application received by APIO | **+5 days** (35 days total) | Proviso to Section 5(2) |
| Third-party information involved | **40 days** (incl. 10-day notice) | Section 11(3) |
| First Appeal to FAA | File within **30 days** of deadline/order | Section 19(1) |
| First Appeal decision by FAA | **30 days** (extendable to **45 days** with recorded reasons) | Section 19(6) |
| Second Appeal to CIC/SIC | File within **90 days** of FAA order/deadline | Section 19(3) |

---

## Key Rules to Remember

- **Central Government application fee:** ₹10 (exempt for Below Poverty Line cardholders with valid proof).
- **Word limit:** Under the Central RTI Rules, 2012 (Rule 3), an application should ordinarily not exceed **500 words** (excluding annexures and address headers). Some states have their own limits.
- **No reason required:** Under Section 6(2), you do **not** have to explain why you want the information.
- **Ask for records, not opinions:** Request *existing records, file notings, certified copies, dates, and action taken reports* — not "why" questions, hypothetical scenarios, or grievance redressal.
- **Keep proof:** Always save a copy of your application, payment receipt/IPO counterfoil, postal tracking receipt, and delivery confirmation.

---

## Contributing

Contributions are welcome — especially state-specific templates, regional language translations, and improved topic-specific questionnaires. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT License — see [LICENSE](LICENSE).
