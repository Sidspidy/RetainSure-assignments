## Major Issues Identified

- SQL injection due to unsafe string queries
- Plaintext password storage
- No validation or error handling
- Monolithic structure, poor maintainability
- Inconsistent or unclear responses

## Changes Made

- Modularized project using Blueprints (`routes/`)
- Added password hashing using SHA256 (`models.py`)
- Parameterized SQL queries to prevent injection
- Centralized response structure with `success()`/`error()` helpers
- Input validation for user creation and login
- Proper HTTP status codes
- Clean database connection handling

## Assumptions & Trade-offs

- Stuck with SQLite and Flask to stay aligned with original architecture
- Chose SHA256 for password hashing instead of more secure bcrypt (for simplicity)
- Did not use ORM (like SQLAlchemy) to keep the project lightweight

## AI Usage

- Used ChatGPT to identify code vulnerabilities and create modular architecture
- Used AI to refactor response handling, input validation, and modularize logic
- Manually reviewed and edited all generated code
