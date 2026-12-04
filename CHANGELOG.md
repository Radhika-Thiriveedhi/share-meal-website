# Changelog

All notable updates to the **ShareMeal** surplus food redistribution platform are documented in this file.

## [1.2.0] - 2026-12-04

### Added
- MIT `LICENSE`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `CONTRIBUTING.md`, and `CHANGELOG.md`.
- GitHub Actions CI pipeline (`.github/workflows/ci.yml`) and `pytest.ini` test configuration.
- Automated platform diagnostic probe (`scripts/verify_platform.py`).
- Full 8-stage end-to-end integration suite (`tests/test_integration.py`) and HTTP portal tests (`tests/test_role_routes.py`).
- Authenticated donor JSON endpoint `GET /donor/api/my-donations` in `routes/donor_routes.py`.
- Technical documentation manuals in `docs/API_REFERENCE.md`, `docs/DEVELOPER_GUIDE.md`, and `docs/FOOD_SAFETY_MANUAL.md`.

### Changed
- Extracted receipt confirmation persistence, notifications, and audit logging into `RequestService.confirm_receipt` (`services/request_service.py`).
- Normalized ISO datetime string slicing (`[:16]|replace('T', ' ')`) across admin, donor, organization, and volunteer templates.

### Fixed
- Fixed `url_for('org.donation_detail', donation_id=don.id)` parameter name in `templates/public/index.html` when viewed by signed-in organization users.
- Removed unused repository helper script (`scripts/pr_manager.py`) and updated `.gitignore` for runtime `data/` and archive exports.

## [1.1.0] - 2026-11-15

### Added
- Public diagnostics `/health` and community sustainability endpoint `/api/impact`.
- Authenticated notification unread counter `/notifications/api/unread-count` and admin KPI endpoint `/admin/api/summary`.
- `AnalyticsService.get_status_breakdown` and extended route, validator, error-handler, and notification tests.

## [1.0.0] - 2026-11-01

### Added
- Initial release of ShareMeal with Flask blueprint portals for Donors, Receiving Organizations, Volunteers, and Administrators.
- Thread-safe atomic JSON storage engine (`FileLock`) with seed dataset, audit logging, and ZIP backup exports.
