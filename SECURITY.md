# Security Policy

## Supported Versions

Only the latest release on the `main` branch receives active security patches and food-safety workflow updates.

| Version | Supported |
| ------- | --------- |
| `main` (1.2.x) | Yes |
| `< 1.1.0` | No |

## Reporting a Vulnerability

Please **do not** disclose security vulnerabilities publicly through GitHub issues.
If you discover a vulnerability involving authentication, session handling, CSRF protection, file-storage locking, or privilege boundaries:

1. Email the maintainer (`radhikathiriveedhi@gmail.com`) with steps to reproduce and affected file paths.
2. Allow up to 72 hours for initial triage and verification.
3. Coordinated disclosure will be documented in `CHANGELOG.md` once a patch is merged.

## Built-in Protections

- Password hashing with `werkzeug.security` (`pbkdf2:sha256`).
- Session-scoped CSRF token generation and server-side validation utilities.
- Thread- and process-safe atomic JSON updates via `filelock`.
- Role-based and verification-status access decorators across all portal blueprints.
