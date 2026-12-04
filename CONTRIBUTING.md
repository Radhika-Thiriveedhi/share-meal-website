# Contributing to ShareMeal

Thank you for helping improve **ShareMeal** and strengthen surplus food redistribution workflows!

## Getting Started

1. Clone the repository and create a Python 3.11+ virtual environment:
   ```bash
   python -m venv venv
   pip install -r requirements.txt
   ```
2. Run the test suite locally before making edits:
   ```bash
   python -m pytest -v
   ```
3. Run the platform health verification probe:
   ```bash
   python scripts/verify_platform.py
   ```

## Pull Request Guidelines

- Branch from an up-to-date `main` branch (`feat/...`, `fix/...`, `refactor/...`, `test/...`, `docs/...`, `ci/...`).
- Keep commits focused and follow Conventional Commits (`feat:`, `fix:`, `refactor:`, `test:`, `docs:`, `ci:`).
- Ensure every new route, validator, or service transition includes automated `pytest` coverage using isolated `tmp_path` test fixtures (`test_data_dir`).
- Maintain strict adherence to role authorization decorators and non-overbooking inventory invariants.
