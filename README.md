# Event Ticket Booking System

A full-stack event ticket booking application being developed for the Incubyte TDD assessment.



## Tech Stack

### Backend
- Python
- FastAPI
- SQLite
- SQLAlchemy
- Pydantic / Pydantic Settings
- bcrypt for password hashing
- python-jose for JWT handling
- Pytest and HTTPX for automated tests

### Frontend
- React
- TypeScript (if used)
- Tailwind CSS

Update this section to match the technologies actually present in the repository.

## Planned Features

- User registration and login
- Password hashing and verification
- JWT-based authentication
- Role-based access for regular users and administrators
- Upcoming event listing and event search/filtering
- Admin event creation, update, deletion and seat management
- Ticket booking and booking history
- Booking cancellation with seat restoration
- Automated tests for business rules and edge cases

Only mark a feature as complete once it is implemented and tested.

## Backend Structure

The backend is organized by responsibility so that HTTP handling, validation, business rules and database access remain separate.

```text
backend/
├── app/
│   ├── core/             # Configuration and security utilities
│   ├── database/         # Database engine and session management
│   ├── models/           # SQLAlchemy models
│   ├── schemas/          # Pydantic request/response schemas
│   ├── modules/
│   │   ├── auth/         # Authentication routes and services
│   │   ├── events/       # Event routes, services and repositories
│   │   └── bookings/     # Booking routes, services and repositories
│   └── main.py           # FastAPI application entry point
├── tests/                # Automated tests
├── .env.example          # Example environment configuration
└── requirements.txt
```

The exact structure may evolve during implementation. Keep this diagram synchronized with the actual repository.

## Local Setup

### 1. Prerequisites

Install:
- Python 3.10 or newer
- Git
- VS Code (or another Python IDE)

### 2. Create and activate a virtual environment

From the repository root in PowerShell:

```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use Command Prompt:

```cmd
venv\Scripts\activate.bat
```

### 3. Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If `requirements.txt` has not yet been created or updated, install the packages used by the current backend implementation and then regenerate it:

```powershell
pip install fastapi uvicorn sqlalchemy pydantic-settings bcrypt "python-jose[cryptography]" pytest httpx alembic
pip freeze > requirements.txt
```

### 4. Configure environment variables

Create a local `.env` file in the backend directory. Use `.env.example` as the template.

Example:

```env
SECRET_KEY=replace_with_a_long_random_secret
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

Generate a secret key locally:

```powershell
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

Never commit `.env` or real secrets to version control.

### 5. Run the API

From the `backend` directory:

```powershell
uvicorn app.main:app --reload
```

When the server starts, open:

- API root: http://127.0.0.1:8000/
- Interactive Swagger documentation: http://127.0.0.1:8000/docs
- ReDoc documentation: http://127.0.0.1:8000/redoc

These URLs are available only while the local server is running.

## Running Tests

From the `backend` directory:

```powershell
pytest -v
```

Run one test module:

```powershell
pytest tests/test_security.py -v
```

Use a separate test database/configuration so tests do not modify development data. Record the actual test command and results in the submission test report.

## API Overview

The assessment requires these API operations. Implement and document each route as it is added.

| Method | Endpoint | Purpose | Access |
|---|---|---|---|
| POST | `/api/auth/register` | Register a user | Public |
| POST | `/api/auth/login` | Log in and receive a token | Public |
| GET | `/api/events` | List upcoming events | Authenticated |
| GET | `/api/events/search` | Search/filter events | Authenticated |
| POST | `/api/events` | Create an event | Admin |
| PUT | `/api/events/{id}` | Update an event | Admin |
| DELETE | `/api/events/{id}` | Delete an event | Admin |
| POST | `/api/events/{id}/book` | Book tickets | Authenticated |
| POST | `/api/events/{id}/add-seats` | Add seats | Admin |
| GET | `/api/bookings/me` | View own bookings | Authenticated |
| POST | `/api/bookings/{id}/cancel` | Cancel own booking | Booking owner |

## Important Business Rules

Implement and test the assessment's business rules:

- Event codes must be unique.
- Ticket quantity must be a whole number of at least one.
- A booking cannot exceed the available seat count.
- Invalid booking requests must not change the available seat count.
- Events that have already started cannot be booked.
- Every successful booking stores the user, event, ticket quantity, booking-time total price, booking timestamp and status.
- Only the booking owner can cancel a booking.
- Cancellation is allowed only before the event starts.
- A booking cannot be cancelled more than once.
- A successful cancellation restores the booked seats.
- Booking and seat updates must be performed atomically to prevent overbooking.

## Security Notes

- Store password hashes, never plain-text passwords.
- Keep signing keys and credentials in environment variables.
- Do not include passwords or other secrets in JWT claims.
- Validate JWT signatures and expiration.
- Enforce authorization on the backend; frontend checks are not security controls.
- Derive the acting user from the verified token, not from a user ID supplied by the client.
- Avoid returning password hashes in API responses.

## Development Approach: TDD

Follow Red-Green-Refactor:

1. **Red:** Write a focused test that fails for the expected reason.
2. **Green:** Implement the smallest change that makes the test pass.
3. **Refactor:** Improve the code while keeping the tests green.

Use small, descriptive Git commits that reflect the work performed. Keep tests for authentication, event management, search, booking, cancellation, authorization and inventory edge cases.





