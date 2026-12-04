# ShareMeal — Beginner Developer & Operating Guide (VS Code on Windows)

Welcome to the **ShareMeal** development team! This guide is written specifically for developers using **Visual Studio Code on Windows 10/11**.

---

## 1. Project Prerequisites

Ensure you have the following installed on your Windows machine:
1. **Python 3.11.x**: [Download from python.org](https://www.python.org/downloads/) (Make sure to check *"Add python.exe to PATH"* during installation).
2. **Visual Studio Code**: [Download VS Code](https://code.visualstudio.com/).
3. **Python VS Code Extension**: Search for `Python` by Microsoft in the Extensions view (`Ctrl+Shift+X`).

---

## 2. Opening the Project in VS Code

1. Launch Visual Studio Code.
2. Select **File > Open Folder...** (`Ctrl+K Ctrl+O`).
3. Select `share-meal-website` (or your repository clone directory).
4. Open the integrated terminal by pressing `Ctrl+\`` (backtick) or selecting **Terminal > New Terminal**.
5. Ensure your terminal is running **PowerShell**.

---

## 3. Installing Dependencies

Run the following command in PowerShell:

```powershell
pip install -r requirements.txt
```

*Note: ShareMeal does not require any database drivers or external cloud SDKs. All dependencies are lightweight, standard open-source tools.*

---

## 4. Understanding the Project Structure

```
share-meal-website/
├── app.py                      # Application Factory & entry point
├── config.py                   # Centralized configuration & constants
├── requirements.txt            # Python dependencies
│
├── storage/                    # Storage engine (No SQL / No MongoDB)
│   ├── json_storage.py         # FileLock + atomic file operations
│   ├── models.py               # Data models with validation
│   └── seed_data.py            # Realistic sample dataset
│
├── services/                   # Encapsulated business logic
│   ├── auth_service.py         # User registration, login, verification
│   ├── donation_service.py     # Food donation lifecycle & deadline sweep
│   ├── request_service.py      # Quantity reservation & receipt confirmation
│   ├── volunteer_service.py    # Courier missions & dispatch tracking
│   ├── safety_service.py       # Quarantine & health report investigations
│   ├── analytics_service.py    # Live calculations (CO2, water, volume)
│   ├── backup_service.py       # Compressed JSON database archives
│   ├── audit_service.py        # Security & operational audit trails
│   └── notification_service.py # Internal notifications queue
│
├── routes/                     # Flask Blueprints
│   ├── public_routes.py        # Landing, mission, terms, safety pages
│   ├── auth_routes.py          # Login, role-based registration, logout
│   ├── donor_routes.py         # Donor portal & donation management
│   ├── org_routes.py           # NGO portal, browsing, request dispatch
│   ├── volunteer_routes.py     # Volunteer portal, pickup/delivery tracking
│   ├── admin_routes.py         # Platform governance, verification, analytics
│   └── notification_routes.py # In-app notification alerts
│
├── templates/                  # Jinja2 HTML templates (Zero Blue theme)
├── static/                     # CSS, vanilla JS, SVG icons
├── tests/                      # Automated pytest unit & integration suite
└── docs/                       # Compliance & developer documentation
```

---

## 5. Running the Application Locally

Start the local development server:

```powershell
python app.py
```

You should see:
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
```

Open your browser and visit: **[http://127.0.0.1:5000](http://127.0.0.1:5000)**.

---

## 6. Pre-Configured Test Accounts (One-Click Login)

The platform comes pre-seeded with realistic sample accounts. You can click the **Quick Fill Test Accounts** buttons on the login page:

| Role | Email | Password | Organization / Name |
| :--- | :--- | :--- | :--- |
| **Administrator** | `admin@sharemeal.org` | `Admin@123` | Platform Governance |
| **Donor** | `greenbites@restaurant.com` | `Donor@123` | GreenBites Bistro |
| **Receiving Org** | `hopehaven@shelter.org` | `Org@123` | Hope Haven Shelter |
| **Volunteer** | `alex.rivera@volunteer.org` | `Vol@123` | Rapid Transit Volunteer |

---

## 7. Testing Features Step-by-Step

### Test 1: Complete Donation & Distribution Lifecycle
1. **Sign in as Donor** (`greenbites@restaurant.com` / `Donor@123`).
   - Go to **Create Donation**.
   - Fill in: Food name ("Fresh Herb Roasted Chicken"), Category ("Cooked Meals"), Quantity (30 portions), Storage ("Hot Held 60°C+"), Pickup Address.
   - Click **Publish Food Donation**. Notice status is `available`.
2. **Sign in as Receiving Org** (`hopehaven@shelter.org` / `Org@123`).
   - Click **Browse Surplus Food**.
   - Find the newly published listing and click **Request Food**.
   - Enter Quantity: `15 portions`, Beneficiaries: `Shelter residents`.
   - Submit request. Status is `pending`.
3. **Sign back in as Donor** (`greenbites@restaurant.com`).
   - Go to **Incoming Requests**.
   - Click **Review Request** and click **Approve Request**.
   - Notice: 15 portions become `reserved`, 15 remain `available`.
4. **Sign in as Volunteer** (`alex.rivera@volunteer.org` / `Vol@123`).
   - Go to **Available Missions**.
   - Click **Accept Mission**. Status transitions to `volunteer_assigned`.
   - Click **Confirm Pickup**. Record temperature check and packaging condition.
   - Click **Confirm Delivery**. Record delivery handoff at the shelter.
5. **Sign back in as Receiving Org** (`hopehaven@shelter.org`).
   - Go to **My Requests**.
   - Click **Inspect & Confirm Receipt**. Rate 5 stars and submit feedback.
   - The loop is closed: status transitions to `receipt_confirmed`.
6. **Sign in as Administrator** (`admin@sharemeal.org` / `Admin@123`).
   - View **Verified Platform Analytics** at `/admin/analytics`.
   - Notice the 15 portions have been counted toward **Distributed Volume**, and greenhouse gas emissions averted are updated dynamically!

### Test 2: Food Safety Reporting & Instant Quarantine
1. Sign in as Receiving Org or Volunteer.
2. On any active food request or listing, click **Report Safety Concern**.
3. Select issue ("Signs of spoilage / sour smell / broken cold chain").
4. Submit report.
5. Notice: The donation is **immediately blocked from collection** and moved to `safety_review`.
6. Sign in as Administrator (`admin@sharemeal.org`) and go to **Food Safety Incident Queue**.
7. Review the quarantined batch, conduct investigation, and mark as **Discard / Cancelled** or **Approved**.

---

## 8. Running Automated Tests

Run the full automated test suite using PowerShell:

```powershell
pytest
```

To run a specific test file:
```powershell
pytest tests/test_integration.py -v
```

---

## 9. Running Platform Sanity Check

Run the automated diagnostics script:

```powershell
python scripts/verify_platform.py
```

This verifies all 6 JSON databases, tests 12 public routes, and verifies analytics metrics.

---

## 10. Database Backups & Resetting Sample Data

### On-Demand Backup:
1. Sign in as Administrator.
2. Go to **Database Backups** (`/admin/backups`).
3. Click **Create Snapshot Archive Now**. A timestamped `.zip` containing all JSON files is created in `data/backups/`.

### Resetting to Fresh Sample Data:
If you want to reset your local data back to the clean seed dataset:
```powershell
python -c "from storage.seed_data import seed_database; seed_database(force=True)"
```
