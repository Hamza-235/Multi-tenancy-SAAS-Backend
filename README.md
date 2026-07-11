# Multi-Tenant SaaS Backend
 
A multi-tenant backend built with Django REST Framework. Supports organization-level data isolation, JWT authentication, and role-based access control.
 
## Features
 
- **Multi-tenancy** — Every request is scoped to an organization via the `X-ORG-ID` header, enforced by tenant-aware middleware.
- **JWT Authentication** — Login, token refresh, and session handling via `rest_framework_simplejwt`.
- **Role-Based Access Control (RBAC)** — Roles: `ADMIN`, `MEMBER`, `VIEWER`, enforced through permission decorators.
- **Audit Logging** — Tracks user actions with IP address and metadata.
- **Soft Delete** — Safe removal of records without permanent data loss.
- **Core Models** — Organisation, Membership, Project, Invoice, AuditLog.
## Tech Stack
 
- **Framework:** Django 5.2 + Django REST Framework
- **Auth:** JWT (SimpleJWT)
- **Database:** PostgreSQL (configurable via environment variables)
## Project Structure
 
```
saas_backend/
├── core/
│   ├── auth/            # JWT & authentication logic
│   ├── constants/        # Role definitions
│   ├── middleware/       # Tenant isolation middleware
│   ├── models/            # Organisation, Membership, Project, Invoice, AuditLog
│   ├── permissions/       # RBAC decorators & checks
│   ├── serializers/       # DRF serializers
│   ├── services/           # JWT & audit services
│   ├── tests/               # Test suite (auth, permissions, tenant isolation, security)
│   └── views/               # API views
├── saas_backend/
│   ├── settings/          # base / dev / prod settings
│   └── urls.py
└── manage.py
```
 
## Setup
 
1. **Clone and install dependencies**
```bash
   git clone <repo-url>
   cd saas_backend
   pip install django djangorestframework djangorestframework-simplejwt psycopg2-binary
```
 
2. **Configure environment variables**
   Create a `.env` file (or export directly) with:
```
   DB_ENGINE=django.db.backends.postgresql
   DB_NAME=your_db_name
   DB_USER=your_db_user
   DB_PASSWORD=your_db_password
   DB_HOST=localhost
   DB_PORT=5432
```
 
3. **Run migrations**
```bash
   python manage.py migrate
```
 
4. **Start the server**
```bash
   python manage.py runserver
```
 
## API Endpoints
 
| Endpoint | Method | Description |
|---|---|---|
| `/api/organisation/` | POST | Create a new organisation |
| `/api/auth/login/` | POST | Obtain JWT access & refresh tokens |
| `/api/auth/refresh/` | POST | Refresh access token |
| `/api/projects/` | GET/POST | List or create projects (org-scoped) |
 
All non-exempt endpoints require an `X-ORG-ID` header identifying the tenant organization.
 
## Testing
 
Run the test suite covering JWT security, permissions, tenant isolation, audit logs, and soft delete:
```bash
python manage.py test core.tests
```
 
## Security Notes
 
- Tenant isolation is enforced at the middleware level — every request must carry a valid `X-ORG-ID` header (except auth/admin/static routes).
- RBAC decorators guard views against unauthorized role access.
- Audit logs capture IP address and action metadata for traceability.

 
