# ShareMeal — Surplus Food Redistribution Platform

[![Python](https://img.shields.io/badge/Python-3.11-2D5A27.svg)](https://python.org)
[![Framework](https://img.shields.io/badge/Framework-Flask_3.0-2D5A27.svg)](https://flask.palletsprojects.com)
[![Storage](https://img.shields.io/badge/Storage-Concurrency_Safe_JSON-D97706.svg)](#technology-stack)
[![Tests](https://img.shields.io/badge/Tests-36_Passing-2D5A27.svg)](#automated-testing)
[![License: MIT](https://img.shields.io/badge/License-MIT-D97706.svg)](LICENSE)
[![CI](https://github.com/Radhika-Thiriveedhi/share-meal-website/actions/workflows/ci.yml/badge.svg)](https://github.com/Radhika-Thiriveedhi/share-meal-website/actions/workflows/ci.yml)
[![Design](https://img.shields.io/badge/Palette-Muted_Forest_Green_%26_Soft_Amber-2D5A27.svg)](#humanized-uiux-design)

**ShareMeal** is a production-grade, humanized web platform built with Python 3.11 and Flask. It bridges the gap between surplus food generators (*restaurants, hotels, supermarkets, bakeries, event organizers*) and food assistance organizations (*shelters, soup kitchens, community pantries, NGOs*) through background-checked volunteer couriers.

Repository: **[https://github.com/Radhika-Thiriveedhi/share-meal-website](https://github.com/Radhika-Thiriveedhi/share-meal-website)**

---

## 8-Stage Food Rescue Lifecycle

ShareMeal enforces strict non-overbooking quantity reservation logic throughout the redistribution pipeline:

```
[ Available Surplus ]
        │
        ▼ (Charity submits request)
[ Request Received ]
        │
        ▼ (Donor reviews and approves; quantity reserved)
[ Confirmed / Reserved ]
        │
        ▼ (Volunteer courier accepts mission)
[ Volunteer Assigned ]
        │
        ▼ (Volunteer inspects temperature & collects food)
[ Picked Up ]
        │
        ▼ (Volunteer delivers to destination kitchen)
[ Delivered ]
        │
        ▼ (Charity supervisor inspects food & rates transfer)
[ Receipt Confirmed ]
        │
        ▼ (All reserved portions completed)
[ Completed ]
```

### State Guards & Exception Flows:
- **Instant Digital Quarantine (`safety_review`)**: Reporting unsafe food, broken containers, or thermal failure immediately locks the listing and freezes collection until administrative resolution.
- **Dynamic Reservation Management**: Only approved requests reserve food. If a charity request is rejected or cancelled, portions are instantly released back to `quantity_available`.
- **Automatic Expiration Sweep**: Expired listings past their collection deadline are automatically transitioned to `expired` without allowing stale requests.

---

## Dedicated Role Dashboards

### 1. Donor Portal (`/donor/dashboard`)
- Multi-establishment registration (Restaurants, Hotels, Supermarkets, Bakeries, Event Organizers).
- Publish surplus with strict food-safety metadata: preparation timestamp, collection deadline, storage conditions, packaging integrity, and allergen disclosures.
- Review incoming charity portion requests; approve or reject with custom feedback.
- Monitor courier dispatch, pickup temperature check, and real-time delivery handoff.
- View donation history and charity inspection ratings (1 to 5 stars).

### 2. Receiving Organization Portal (`/org/dashboard`)
- Non-profit onboarding (Shelters, Community Kitchens, Food Pantries) with 501(c)(3) tax ID verification.
- Browse available surplus food filtered by category, quantity, and collection deadline.
- Request specific portions with intended beneficiaries and transport requirements.
- Inspect delivered food upon arrival, rate donor and courier, and confirm receipt.
- Report food safety violations with immediate digital quarantine.

### 3. Volunteer Courier Portal (`/volunteer/dashboard`)
- Volunteer registration with driver license ID and vehicle cargo capacity.
- Browse approved food dispatches ready for transit.
- Claim collection tasks to unlock donor contact numbers, kitchen dock notes, and transit instructions.
- Log temperature readings upon pickup and confirm physical handoff at the destination shelter.
- Report transit delays, gate closures, or vehicle issues.

### 4. Platform Administration & Governance (`/admin/dashboard`)
- Centralized oversight KPI dashboard: published volume, reserved volume, verified distributed portions.
- Entity verification queue: inspect business registrations, health permits, and tax exemptions.
- User management directory with 1-click account suspension for suspicious activity.
- Surveillance boards for all active surplus listings and dispatch transits.
- Food safety incident queue: investigate quarantined food and enforce resolutions.
- Real-time environmental analytics: EPA-modeled greenhouse gas averted ($2.5\text{ kg CO}_2\text{e} / \text{kg}$) and agricultural water conserved ($450\text{ L} / \text{kg}$).
- Regulatory compliance reports and on-demand CSV data export.
- On-demand timestamped ZIP database snapshot backups.
- Chronological security and operational audit trail with IP address tracking.

---

## Food Safety Standards & Compliance

ShareMeal is designed in strict compliance with the **Bill Emerson Good Samaritan Food Donation Act** (42 U.S. Code § 1791) and public health thermal control rules:
- **Temperature Danger Zone Discipline**: Monitoring the 4°C to 60°C (40°F to 140°F) window.
- **The Big 9 Allergen Check**: Mandatory declaration of Milk, Eggs, Fish, Crustaceans, Tree Nuts, Peanuts, Wheat, Soybeans, and Sesame.
- **Explicit Compliance Notice**: No food is certified as safe based solely on self-reported inputs; digital quarantine, physical temperature probes, and destination sign-offs are required.

---

## Humanized UI/UX Design (Zero Blue Rule)

The design system is crafted specifically for social impact operations:
- **Surface**: Warm White (`#F8F9FA`) and Light Grey (`#EFEFEA`).
- **Brand Primary**: Muted Forest Green (`#2D5A27`) and Deep Pine (`#1E3F1A`).
- **Warning & Attention**: Soft Amber (`#D97706`).
- **Typography**: Dark Charcoal (`#1F2421`) on clean system fonts.
- **Zero Blue Tokens**: No blue colors on buttons, cards, headers, links, or badges anywhere on the platform.
- **Simplicity**: No glassmorphism, no heavy shadows, no unnecessary AI animations. Compact, practical, accessible tables and clear validation cues.

---

## Architecture & Storage Engine

```
share-meal-website/
├── app.py                      # Flask Application Factory & Global Context
├── config.py                   # Centralized Configuration & Safety Enums
├── storage/                    # Concurrency-Safe Pure JSON Engine
│   ├── json_storage.py         # FileLock + Atomic Temp-File Replacement
│   ├── models.py               # Typed Factory Models
│   └── seed_data.py            # Complete Sample Dataset
├── services/                   # Modular Business Services
│   ├── auth_service.py         # Passwords, Sessions, Role Validation
│   ├── donation_service.py     # Listings, Deadlines, Sweeper
│   ├── request_service.py      # Requests, Reservations, Confirmations
│   ├── volunteer_service.py    # Courier Missions & GPS/Dock Tracking
│   ├── safety_service.py       # Quarantine & Incident Investigations
│   ├── analytics_service.py    # Real-Time Stored Record Analytics
│   ├── backup_service.py       # ZIP Snapshot Backups
│   ├── audit_service.py        # Audit Trail Logging
│   └── notification_service.py # Internal In-App Notifications Queue
├── routes/                     # Blueprint Controllers
├── templates/                  # Jinja2 Semantic HTML Templates
├── static/                     # Modular CSS & Vanilla JS
├── tests/                      # Pytest Unit & Integration Suite
└── docs/                       # Developer, Safety, & API Manuals
```

### Storage Guarantees:
- **100% Pure JSON**: No MySQL, SQLite, MongoDB, or external database engines.
- **Process Safety**: Uses `FileLock` to prevent race conditions during concurrent reads and writes.
- **Crash Resilience**: Writes to a temporary `.tmp` file and executes atomic rename (`os.replace`) to prevent corruption.

---

## Quick Start (VS Code on Windows)

### 1. Open PowerShell & Install Dependencies
```powershell
pip install -r requirements.txt
```

### 2. Run the Platform
```powershell
python app.py
```
Open **[http://127.0.0.1:5000](http://127.0.0.1:5000)** in your browser.

---

## One-Click Demo Accounts

The login page includes **Quick Fill Test Accounts** for instant testing:

| Role | Email | Password | Organization / Name |
| :--- | :--- | :--- | :--- |
| **Administrator** | `admin@sharemeal.org` | `Admin@123` | Platform Governance |
| **Donor (Bistro)** | `greenbites@restaurant.com` | `Donor@123` | GreenBites Bistro |
| **Donor (Bakery)** | `artisano@bakery.com` | `Donor@123` | Artisano Bakery |
| **Receiving Org** | `hopehaven@shelter.org` | `Org@123` | Hope Haven Shelter |
| **Receiving Org** | `nourishall@ngo.org` | `Org@123` | NourishAll Community Kitchen |
| **Volunteer** | `alex.v@volunteer.org` | `Vol@123` | Active Transit Volunteer |

---

## Automated Testing & Health Check

Run the full pytest suite (36 automated unit, route, and end-to-end integration tests):
```powershell
pytest
```

Run the automated platform diagnostic probe:
```powershell
python scripts/verify_platform.py
```

---

## JSON API Endpoints

- `GET /health` — Service health diagnostics
- `GET /api/impact` — Live community food rescue and sustainability metrics
- `GET /notifications/api/unread-count` — Authenticated user unread notification count
- `GET /donor/api/my-donations` — Signed-in verified donor listing inventory summary
- `GET /admin/api/summary` — Admin analytics KPI summary

---

## Documentation & Community

- [Architecture & API Reference](docs/API_REFERENCE.md)
- [Food Safety & Compliance Manual](docs/FOOD_SAFETY_MANUAL.md)
- [Developer Operating Guide](docs/DEVELOPER_GUIDE.md)
- [Contributing Guidelines](CONTRIBUTING.md) • [Code of Conduct](CODE_OF_CONDUCT.md) • [Security Policy](SECURITY.md) • [Changelog](CHANGELOG.md)
- [Contributors](CONTRIBUTORS.md)

---

## License

Released under the [MIT License](LICENSE).
