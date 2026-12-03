## 1. Application Overview

Secure Ticketing System for IT Helpdesk is a web application made to manage internal IT support requests within an organisation. The system uses role based access control to separate the responsibilities of Employees, Agents and Administrators throughout the ticket lifecycle. This application is developed using Python, Django, SQLite and Django's template engine.

## Entry Points

The following table identifies the entry points of the application, the users authorised to access them and the data they accept.

| ID | Entry point | Path | Who can use it | Accepts |
|---|---|---|---|---|
| EP1 | Site root | / | Anyone | HTTP GET request, redirects to EP4 |
| EP2 | Login Page | /accounts/login/ | Anyone | Username, Password, POST request with a CSRF token |
| EP3 | Logout | /accounts/logout/ | Authenticated users | POST request with a CSRF token |
| EP4 | Home | /tickets/home/ | Authenticated users | GET request |
| EP5 | My tickets | /tickets/ | Employee | GET request |
| EP6 | Create ticket | /tickets/create/ | Employee | Title, description,POST request with a CSRF token |
| EP7 | View ticket details | /tickets/<int:ticket_id>/ | Employee | Ticket ID |
| EP8 | Edit ticket | /tickets/<int:ticket_id>/edit/ | Employee | Ticket ID, title, description, POST request with a CSRF token |
| EP9 | Approve ticket closure | /tickets/<int:ticket_id>/approve/ | Employee | Ticket ID, POST request with a CSRF token |
| EP10 | Reopen ticket | /tickets/<int:ticket_id>/reopen/ | Employee | Ticket ID, POST request with a CSRF token |
| EP11 | Assigned tickets | /tickets/assigned/ | Agent | GET request |
| EP12 | View assigned ticket | /tickets/assigned/<int:ticket_id>/ | Agent | Ticket ID, GET request, Resolution notes, POST request with a CSRF token |
| EP13 | Start ticket | /tickets/assigned/<int:ticket_id>/start/ | Agent | Ticket ID, POST request with a CSRF token |
| EP14 | Resolve ticket | /tickets/assigned/<int:ticket_id>/resolve/ | Agent | Ticket ID, POST request with a CSRF token |
| EP15 | Django admin login | /admin/login/ | Anyone | Username, password, POST request with a CSRF token  |
| EP16 | Admin ticket management | /admin/tickets/ticket/ and subpaths | Authorised admin staff | Ticket ID, ticket fields, POST request with a CSRF token |
| EP17 | Admin user management | /admin/auth/user/ and subpaths | Authorised admin staff | User details, passwords, groups and permissions, POST request with a CSRF token |
| EP18 | Admin group management | /admin/auth/group/ and subpaths | Superuser only | Group names, permissions, POST request with a CSRF token |
| EP19 | HTTP headers and cookies | All endpoints | Anyone | HTTP headers, session cookies, CSRF cookies |
