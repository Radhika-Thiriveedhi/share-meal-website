# ShareMeal — Architecture & Route API Reference

ShareMeal is built using a clean, layered modular architecture:
- **Routes / Controllers**: Handle HTTP requests, parse query/form inputs, verify sessions & CSRF, and return responses.
- **Services**: Encapsulate pure business rules, workflow state transitions, inventory calculations, and audit logging.
- **Storage**: Centralized thread-safe and process-safe JSON file engine with atomic write guarantees (`FileLock`).
- **Data Models**: Typed dictionaries ensuring consistent field structures across the platform.

---

## 1. Storage Schema (`data/*.json`)

### `users.json`
- `id`: Unique string (`usr_...`).
- `email`: Normalized email string.
- `password_hash`: PBKDF2:SHA256 hashed password.
- `role`: One of `['donor', 'organization', 'volunteer', 'admin']`.
- `name`: Contact person name.
- `org_name`: Legal organization name (donors / charities).
- `org_type`: Business category (`restaurant`, `supermarket`, `shelter`, etc.).
- `license_number`: Business registration / driver license ID.
- `tax_id`: Non-profit EIN or tax exempt number.
- `verification_status`: One of `['pending', 'verified', 'rejected']`.
- `is_active`: Boolean (false if suspended by admin).
- `created_at`: ISO timestamp.

### `donations.json`
- `id`: Unique string (`don_...`).
- `donor_id`: Foreign key to `users.json`.
- `food_name`: Description of food items.
- `food_category`: Key from `Config.FOOD_CATEGORIES`.
- `quantity_published`: Float (initial quantity).
- `quantity_reserved`: Float (quantity locked by approved requests).
- `quantity_distributed`: Float (quantity verified delivered and received).
- `quantity_available`: Float (`published - reserved - distributed`).
- `unit`: One of `['portions', 'kg', 'boxes', 'packages', 'liters']`.
- `status`: One of `['available', 'request_received', 'confirmed', 'volunteer_assigned', 'picked_up', 'delivered', 'receipt_confirmed', 'completed', 'cancelled', 'expired', 'safety_review', 'partially_fulfilled']`.
- `preparation_datetime`: ISO timestamp.
- `collection_deadline`: ISO timestamp.
- `storage_conditions`: Key from `Config.STORAGE_CONDITIONS`.
- `packaging_condition`: Key from `Config.PACKAGING_CONDITIONS`.
- `allergens`: List of allergen strings.
- `pickup_address`: Physical collection location.

### `requests.json`
- `id`: Unique string (`req_...`).
- `donation_id`: Foreign key to `donations.json`.
- `organization_id`: Foreign key to `users.json`.
- `quantity_requested`: Float portion count.
- `status`: One of `['pending', 'approved', 'rejected', 'volunteer_assigned', 'picked_up', 'delivered', 'receipt_confirmed', 'cancelled']`.
- `volunteer_id`: Foreign key to `users.json` (assigned courier).
- `rating`: Optional 1-5 integer from charity sign-off.
- `recipient_feedback`: Optional sign-off notes.

### `safety_reports.json`
- `id`: Unique string (`safe_...`).
- `donation_id`: Quarantined listing ID.
- `reported_by_id`: User ID reporting the issue.
- `issue_category`: Spoilage, temperature failure, packaging breach, or allergen omission.
- `status`: `quarantined` or `resolved`.
- `resolution_notes`: Administrator outcome notes.

---

## 2. Blueprint Inventory & Endpoints

### Public Routes (`routes/public_routes.py`)
- `GET /`: Landing page with live impact statistics and recent surplus feeds.
- `GET /about`: Organization mission and zero-waste goals.
- `GET /how-it-works`: Detailed 8-step workflow guide.
- `GET /food-safety`: Public health standards and cold-chain requirements.
- `GET /impact`: Real-time impact metrics and environmental equivalencies.
- `GET /contact`: Inquiry form and support contacts.
- `GET /terms`: Liability disclaimers and Good Samaritan Act explanation.

### Authentication Routes (`routes/auth_routes.py`)
- `GET, POST /login`: Authenticate with session generation and 1-click test fill buttons.
- `GET /logout`: Invalidate session and redirect to landing page.
- `GET /register`: Role selection gateway.
- `GET, POST /register/donor`: Register food donor establishment.
- `GET, POST /register/organization`: Register receiving NGO / community kitchen.
- `GET, POST /register/volunteer`: Register volunteer driver.
- `GET /pending-verification`: Information landing for unverified accounts.
- `GET, POST /profile`: View and update user profile settings.

### Donor Portal (`routes/donor_routes.py`)
- `GET /donor/dashboard`: Donor overview with active listings, pending requests, and distribution counters.
- `GET, POST /donor/donations/create`: Food surplus creation form with strict safety fields.
- `GET /donor/donations`: All surplus listings created by the authenticated donor.
- `GET /donor/donations/<id>`: Detailed view with linked requests and dispatch tracking.
- `GET, POST /donor/donations/<id>/edit`: Edit available food listing.
- `POST /donor/donations/<id>/cancel`: Cancel listing and release reserved requests.
- `GET /donor/requests`: Review incoming NGO portion requests.
- `POST /donor/requests/<id>/approve`: Approve request, reserve food, dispatch volunteer alert.
- `POST /donor/requests/<id>/reject`: Decline request and release inventory.
- `GET /donor/history`: Completed donation receipts with organization ratings.

### Receiving Organization Portal (`routes/org_routes.py`)
- `GET /org/dashboard`: Organization relief portal with requests status.
- `GET /org/browse`: Search, filter by category/deadline, and discover available surplus.
- `GET /org/donations/<id>`: Full food safety, allergen, and donor details.
- `POST /org/donations/<id>/request`: Request specific quantity with capacity and purpose.
- `GET /org/requests`: Track active requests across pending, approved, and transit states.
- `GET /org/requests/<id>`: Detailed view of courier status and contact info.
- `POST /org/requests/<id>/cancel`: Cancel pending or approved request.
- `GET, POST /org/requests/<id>/confirm-receipt`: Inspect delivered food, rate 1-5, and sign off.
- `GET, POST /org/requests/<id>/report-safety`: Report spoiled food, triggering instant quarantine.
- `GET /org/history`: Archive of all received donations.

### Volunteer Courier Portal (`routes/volunteer_routes.py`)
- `GET /volunteer/dashboard`: Courier command center with active mission.
- `GET /volunteer/tasks`: List approved food requests needing pickup.
- `GET /volunteer/tasks/<id>`: View collection deadline, donor dock notes, and route.
- `POST /volunteer/tasks/<id>/accept`: Claim dispatch mission.
- `POST /volunteer/tasks/<id>/confirm-pickup`: Verify donor handoff and temperature.
- `POST /volunteer/tasks/<id>/confirm-delivery`: Verify delivery handoff at charity.
- `POST /volunteer/tasks/<id>/report-issue`: Log delay, vehicle breakdown, or gate closure.
- `GET /volunteer/history`: Log of completed missions.

### Platform Governance & Admin (`routes/admin_routes.py`)
- `GET /admin/dashboard`: Global oversight KPIs, pending reviews, and system alerts.
- `GET /admin/verifications`: Entity verification queue.
- `POST /admin/verifications/<id>/approve`: Approve donor, charity, or volunteer.
- `POST /admin/verifications/<id>/reject`: Reject registration with explanatory feedback.
- `GET /admin/users`: User directory with role filtering and account suspension toggle.
- `POST /admin/users/<id>/toggle-status`: Suspend or reinstate user.
- `GET /admin/donations`: Surveillance board of all donations and quantity allocations.
- `GET /admin/requests`: Network-wide request dispatch monitor.
- `GET /admin/safety-reports`: Quarantined food incidents queue.
- `GET /admin/safety-reports/<id>`: Incident inspection and resolution workspace.
- `POST /admin/safety-reports/<id>/resolve`: Mark incident as discarded or cleared.
- `GET /admin/analytics`: Real-time analytics, category distributions, and leaderboards.
- `GET /admin/reports`: Regulatory export hub for tax compliance and health inspections.
- `GET /admin/reports/export/csv`: Stream platform donations as CSV.
- `GET /admin/audit-logs`: Chronological security and operational audit trail.
- `GET /admin/backups`: Snapshot archive center.
- `POST /admin/backups/create`: Generate timestamped zip archive of active databases.
- `GET /admin/backups/download/<filename>`: Download backup archive.

### Notifications (`routes/notification_routes.py`)
- `GET /notifications`: List all user notifications.
- `GET /notifications/<id>/read`: Mark notification as read and redirect to target resource.
- `GET /notifications/read-all`: Mark all unread notifications as read.
