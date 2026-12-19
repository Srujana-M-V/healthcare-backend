
# Healthcare Management Backend API

A RESTful healthcare management backend built using Django, Django REST Framework, and PostgreSQL. The application provides JWT-based authentication, patient management, doctor management, and patient-doctor mapping with user-level access control.

## Features

- User registration and login using JWT authentication.
- Access and refresh token support.
- Patient CRUD operations with user-specific data isolation.
- Doctor CRUD operations with shared read access and owner-only modifications.
- Patient-doctor assignment and management.
- Duplicate patient-doctor mapping prevention.
- Phone number and date-of-birth validation.
- Environment-based configuration for sensitive credentials.
- Interactive API documentation using Swagger UI and ReDoc.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Programming language |
| Django | Backend framework |
| Django REST Framework | REST API development |
| PostgreSQL | Relational database |
| Simple JWT | Authentication |
| Psycopg | PostgreSQL connectivity |
| Python-dotenv | Environment configuration |
| DRF Spectacular | API documentation |

## Project Structure

```text
healthcare-backend/
├── accounts/
├── config/
├── patients/
├── doctors/
├── mappings/
├── .env.example
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Srujana-M-V/healthcare-backend.git
cd healthcare-backend
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Activate on Linux or macOS:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure PostgreSQL

Ensure PostgreSQL is installed and running.

Create a database using pgAdmin or PostgreSQL:

```sql
CREATE DATABASE healthcare_db;
```

### 5. Configure environment variables

Create a `.env` file using `.env.example` as a reference.

Generate a Django secret key:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Update the environment variables:

```env
SECRET_KEY=your_generated_secret_key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

DB_NAME=healthcare_db
DB_USER=postgres
DB_PASSWORD=your_database_password
DB_HOST=localhost
DB_PORT=5432
```

The `.env` file must not be committed to version control. DEBUG should be disabled in production.

### 6. Apply database migrations

```bash
python manage.py migrate
```

### 7. Start the development server

```bash
python manage.py runserver
```

The application will be available at:

http://127.0.0.1:8000/

## API Endpoints

### Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/auth/register/` | Register a user |
| POST | `/api/auth/login/` | Obtain JWT tokens |
| POST | `/api/auth/refresh/` | Refresh access token |

### Patient Management

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/patients/` | Create a patient |
| GET | `/api/patients/` | List user's patients |
| GET | `/api/patients/{id}/` | Retrieve patient details |
| PUT | `/api/patients/{id}/` | Update patient |
| PATCH | `/api/patients/{id}/` | Partially update patient |
| DELETE | `/api/patients/{id}/` | Delete patient |

### Doctor Management

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/doctors/` | Create a doctor |
| GET | `/api/doctors/` | List all doctors |
| GET | `/api/doctors/{id}/` | Retrieve doctor details |
| PUT | `/api/doctors/{id}/` | Update doctor |
| PATCH | `/api/doctors/{id}/` | Partially update doctor |
| DELETE | `/api/doctors/{id}/` | Delete doctor |

### Patient-Doctor Mapping

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/mappings/` | Assign a doctor to a patient |
| GET | `/api/mappings/` | List user's mappings |
| GET | `/api/mappings/{patient_id}/` | Retrieve mappings for a patient |
| DELETE | `/api/mappings/{id}/` | Remove a mapping |

**Note:** The GET detail endpoint accepts a patient ID, whereas the DELETE detail endpoint accepts a mapping ID.

## Authentication

Register a user and log in to obtain access and refresh tokens.

Include the access token in protected API requests:

```http
Authorization: Bearer <access_token>
```

- Access token validity: 30 minutes.
- Refresh token validity: 7 days.

When using Swagger UI, click Authorize and enter the access token without the Bearer prefix.

## Sample API Requests

### Register a User

POST `/api/auth/register/`

```json
{
  "name": "Demo User",
  "email": "demo@example.com",
  "password": "ExamplePassword@123"
}
```

### Login

POST `/api/auth/login/`

```json
{
  "email": "demo@example.com",
  "password": "ExamplePassword@123"
}
```

### Create a Patient

POST `/api/patients/`

```json
{
  "name": "Rahul Sharma",
  "date_of_birth": "2000-05-15",
  "gender": "Male",
  "phone": "9876543210",
  "address": "Bangalore, Karnataka"
}
```

### Create a Doctor

POST `/api/doctors/`

```json
{
  "name": "Dr. Priya Sharma",
  "specialization": "Cardiology",
  "email": "priya@example.com",
  "phone": "9876543211"
}
```

### Assign a Doctor to a Patient

POST `/api/mappings/`

```json
{
  "patient": 1,
  "doctor": 1
}
```

Replace the patient and doctor IDs with the actual IDs returned by their creation endpoints.

All sample credentials and records are intended for demonstration purposes only.

## Database Design

The application uses four primary models:

- **User:** Stores registered user information.
- **Patient:** Stores patient details and ownership information.
- **Doctor:** Stores doctor details and ownership information.
- **PatientDoctorMapping:** Stores relationships between patients and doctors.

A database-level unique constraint prevents duplicate patient-doctor assignments.

### Entity Relationships

- One user can create multiple patients.
- One user can create multiple doctors.
- One patient can be assigned multiple doctors.
- One doctor can be assigned to multiple patients.
- PatientDoctorMapping manages the many-to-many relationship between patients and doctors.

## Security and Validation

- JWT-based authentication for protected endpoints.
- Password hashing using Django's authentication system.
- User-specific patient and mapping access.
- Owner-only doctor modification and deletion.
- Phone number format validation.
- Prevention of future dates of birth.
- Duplicate mapping prevention.
- Sensitive configuration stored in environment variables.
- Django ORM for database operations.

## API Documentation

Interactive API documentation is available after starting the development server:

| Documentation | URL |
|---|---|
| Swagger UI | http://127.0.0.1:8000/api/docs/ |
| ReDoc | http://127.0.0.1:8000/api/redoc/ |
| OpenAPI Schema | http://127.0.0.1:8000/api/schema/ |

If port 8000 is already in use, start the server on an alternative port:

```bash
python manage.py runserver 8001
```

Update the documentation URLs accordingly.

## Testing

The APIs were manually tested using Swagger UI.

| Test Scenario | Result |
|---|---|
| User registration and login | Passed |
| Patient CRUD operations | Passed |
| Doctor CRUD operations | Passed |
| Patient-doctor mapping operations | Passed |
| Unauthenticated request rejection | Passed |
| Invalid patient phone number validation | Passed |
| Invalid doctor phone number validation | Passed |
| Future date-of-birth validation | Passed |
| Duplicate mapping prevention | Passed |
| Patient data isolation | Passed |
| Unauthorized patient retrieval | Passed |
| Unauthorized patient modification | Passed |
| Unauthorized patient deletion | Passed |
| Mapping data isolation | Passed |
| Unauthorized mapping retrieval | Passed |
| Unauthorized mapping creation | Passed |
| Unauthorized mapping deletion | Passed |
| Unauthorized doctor modification | Passed |
| Unauthorized doctor deletion | Passed |
| Shared doctor list access | Passed |
| Django system checks | Passed |
| Database migration verification | Passed |

### Project Verification Commands

```bash
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py showmigrations
```

## Author

**Srujana M V**

GitHub: [Srujana-M-V](https://github.com/Srujana-M-V)

Developed as part of the **WhatBytes Backend Developer Internship Assignment**.
## Live Deployment

The Healthcare Management API is deployed on Vercel using Neon PostgreSQL.

## Live Deployment

- **Live API:** [Swagger Documentation](https://healthcare-backend-lac.vercel.app/api/docs/)
- **Hosting Platform:** Vercel
- **Cloud Database:** Neon PostgreSQL

Explore and test the REST API endpoints directly using the interactive Swagger documentation without setting up the project locally.
