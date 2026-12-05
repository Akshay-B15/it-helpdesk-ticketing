# Secure Ticketing System for IT Helpdesk

## Project Title and Overview
The Secure Ticketing System is a web-based application designed to manage IT helpdesk requests through a structured ticket management workflow. Employees can create, view and update their own tickets, while helpdesk agents work on assigned tickets and provide resolution notes. Administrators manage user accounts, ticket assignments and priorities. Employees can approve the closure of resolved tickets or reopen them if the issue persists.

The application supports three user roles: Employee, Agent and Administrator, each with defined responsibilities and access permissions.

Security is a core design principle of the application rather than an additional feature. The system incorporates authentication, role-based access control, secure session management, input validation, injection prevention, audit logging and secure configuration. Threat modelling using the STRIDE methodology helps identify potential security threats, implement appropriate countermeasures and document residual risks.

The application is developed using Python, Django and SQLite, with additional security libraries such as django-axes to strengthen authentication protection. Security controls are evaluated through manual testing, automated testing, static application security testing (SAST) and software composition analysis (SCA).

## Features and Security Objectives

### Functional Features

#### Employee

- Create and view their own tickets.
- Edit ticket titles and descriptions while the ticket is Open.
- View resolution notes provided by the assigned agent.
- Approve the closure of resolved tickets or reopen them if the issue persists.

#### Agent

- View tickets assigned to them.
- Change assigned tickets from Open to In Progress.
- Add and update resolution notes while the ticket is In Progress.
- Mark tickets as Resolved after providing resolution notes.

#### Administrator

Administrators perform the following activities through Django Admin:

- Create and manage user accounts.
- View all tickets, including unassigned tickets.
- Assign tickets to agents and manage ticket priorities.
- Delete duplicate tickets, with administrative actions recorded for accountability.

The intended role-based permissions are defined in the [Permission Matrix](docs/permission_matrix.md).

### Security Objectives

- Authentication (SR-01–SR-03): Prevent unauthorised access through mandatory authentication, secure password storage, password strength requirements and brute-force protection.
- Authorisation (SR-04–SR-06): Enforce role-based access control, ticket ownership, assignment restrictions and valid workflow transitions.
- Session Management (SR-07–SR-08): Protect authenticated sessions through secure cookie attributes, inactivity timeouts, session rotation and secure logout.
- Data Validation and Injection Prevention (SR-09–SR-10): Validate user input and protect against mass assignment, cross-site scripting and SQL injection.
- Logging and Accountability (SR-11): Record significant ticket activities and administrative actions to support accountability and incident investigation.
- Configuration and Error Handling (SR-12): Protect sensitive configuration values, prevent information disclosure through error responses and support secure HTTPS deployment.

Detailed implementation and verification are documented in the [Security Requirements](docs/security_requirements.md). Identified threats, residual risks and security limitations are documented in the [Threat Model](docs/threat_model.md).

## Project Structure

The project follows Django's standard project and application structure, separating application functionality, configuration, security documentation and audit logging.

```
it-helpdesk-ticketing/
├── tickets/
│   ├── migrations/
│   ├── templates/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── ticketing_tool/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── docs/
│   ├── Screenshots/
│   ├── permission_matrix.md
│   ├── security_requirements.md
│   ├── threat_model.md
│   ├── dfd.drawio
│   ├── dfd.png
│   ├── bandit_report.txt
│   └── pip_audit_report.json
├── logs/
│   └── .gitkeep
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

### Directory and File Descriptions

- **`tickets/`** – Contains the core ticketing application, including database models, views, forms, URL routing, administrative configuration and automated tests.
- **`tickets/templates/`** – Contains the ticketing interface, login template and custom 403, 404 and 500 error pages. The custom error pages help prevent internal application details from being exposed to users when debugging is disabled.
- **`ticketing_tool/`** – Contains the main Django project configuration, security settings, root URL routing and server entry points.
- **`docs/`** – Contains the project documentation, including the permission matrix, security requirements, threat model, data flow diagram and security analysis reports.
- **`docs/Screenshots/`** – Contains screenshot evidence of functional and security testing.
- **`logs/`** – Stores the audit log (`audit.log`), which is created at runtime to record significant ticket activities. Log files are excluded from version control through `.gitignore` to prevent potentially sensitive activity records from being published. Only the `.gitkeep` placeholder is committed to preserve the directory structure.
- **`.gitignore`** – Defines files and directories excluded from Git version control.
- **`manage.py`** – Django's command-line utility for running the application, managing database migrations and executing tests.
- **`requirements.txt`** – Lists the Python dependencies required by the application.
- **`README.md`** – Provides the project overview, installation instructions, usage guidelines and security documentation references.

## Setup and Installation Instructions

### Prerequisites

- Python (3.15.2)
- Git
- Windows PowerShell
- Django 6.1.3 (installed through requirements.txt)

**Python compatibility note:** The application was developed and tested using Python 3.15.2. However, this version is outside Django 6.1's officially supported Python versions. A Django-supported Python version is recommended for better compatibility and stability.

### Installation steps

The following instructions describe how to configure and run the application locally on Windows using PowerShell.

| # | Step | Command/Action|
|---|---|---|
| 1 | Clone the repository | `git clone https://github.com/Akshay-B15/it-helpdesk-ticketing.git` followed by `cd it-helpdesk-ticketing` |
| 2 | Create a virtual environment | `python -m venv venv` |
| 3 | Activate the virtual environment | `.\venv\Scripts\Activate.ps1` |
| 4 | Install dependencies | `pip install -r requirements.txt` |
| 5 | Generate a Django secret key | `python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"` |
| 6 | Set the secret key | `$env:DJANGO_SECRET_KEY = "<generated key>"` |
| 7 | Configure optional environment variables | `$env:DJANGO_DEBUG = "True"` for local debugging only. `$env:DJANGO_HTTPS = "True"` for properly configured HTTPS deployments only. Both default to False. |
| 8 | Initialise the database | `python manage.py migrate` |
| 9 | Create a superuser | `python manage.py createsuperuser` |
| 10 | Start the development server | `python manage.py runserver` and open `http://127.0.0.1:8000/` |
| 11 | Configure user roles | Access Django Admin at `http://127.0.0.1:8000/admin/` and configure the required groups, user accounts and permissions. |
| 12 | Run automated tests | `python manage.py test` |

### PowerShell Activation Troubleshooting

If PowerShell prevents the virtual environment activation script from running, the execution policy can be changed for the current user using:
`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

After applying the change, activate the virtual environment again.

### Secret Key and Environment Configuration

The Django secret key is stored in an environment variable rather than being hardcoded into the source code. This prevents accidental exposure through Git version control and supports the secure configuration requirements defined in SR-12.

Replace `<generated key>` with the key generated in Step 5. The secret key must never be committed to the repository or shared publicly.

Environment variables configured using PowerShell's $env: syntax remain available only for the current terminal session. The secret key must be securely retained and configured again when opening a new terminal.

DJANGO_DEBUG must never be set to True in production, as detailed error responses may expose sensitive application information. DJANGO_HTTPS must remain disabled during local HTTP testing and should only be enabled when HTTPS has been properly configured.

### User and Role Configuration

After logging into Django Admin using the superuser account:
- Navigate to Authentication and Authorization → Groups.
- Create two groups named Employee and Agent.
- Navigate to Users and create the required user accounts.
- Assign employee and agent accounts to their corresponding groups without granting staff or superuser privileges.
- For administrator accounts, enable staff status and assign the necessary model-level permissions according to the intended administrative responsibilities.

The group names Employee and Agent must match exactly, including capitalisation, as the application uses these names for server-side role verification.

The intended access permissions are documented in the [Permission Matrix](docs/permission_matrix.md). Known administrative privilege escalation risks are documented in the [Threat Model](docs/threat_model.md).

Note: Django's development server is intended for local development and testing only and is not suitable for production deployment.

## Usage Guidelines

## Security Improvements

## Testing Process

## Contributions and References