# CHANGES.md

## Major Issues Identified
- SQL injection vulnerabilities due to string interpolation in SQL queries.
- Passwords stored and checked in plaintext.
- No data validation for user input (e.g., email format, required fields).
- Poor error handling and inconsistent API responses (plain strings, no status codes).
- Global database connection (not thread-safe).
- No separation of concerns; all logic in one file.

## Changes Made
- All SQL queries now use parameterized queries to prevent SQL injection.
- Passwords are hashed using Werkzeug's `generate_password_hash` and checked with `check_password_hash`.
- Added validation for required fields and email format in user creation and update endpoints.
- All API responses are now JSON and use proper HTTP status codes.
- Database connections are managed per request using a helper function and context manager.
- Improved error handling with try/except blocks and clear error messages.
- Removed global database connection; now using per-request connections.
- Removed plaintext password handling from all endpoints.
- Added basic print statements for audit trail (e.g., user deleted).

## Assumptions & Trade-offs
- Kept the application as a single file for simplicity, but modularization (e.g., blueprints, models) is recommended for larger projects.
- Did not implement advanced validation (e.g., password strength, duplicate email checks) due to time constraints.
- Did not add authentication tokens or session management; login returns success/failure only.
- Used SQLite for simplicity; for production, a more robust DB and connection pooling should be used.

## What I'd Do With More Time
- Add unit and integration tests for all endpoints.
- Modularize the codebase (separate routes, models, services).
- Implement user registration constraints (unique email, password strength).
- Add logging and monitoring.
- Use environment variables for configuration (e.g., DB path, secret keys).
- Implement authentication tokens (JWT) and session management.
- Add rate limiting and other security features.

## AI Usage
- Used GitHub Copilot to assist with code refactoring, security improvements, and documentation.
- All code was reviewed and modified for correctness and clarity.
- No code was accepted without manual review.
