## 1. Application Overview

Secure Ticketing System for IT Helpdesk is a web application made to manage internal IT support requests within an organisation. The system uses role based access control to separate the responsibilities of Employees, Agents and Administrators throughout the ticket lifecycle. This application is developed using Python, Django, SQLite and Django's template engine.


## 2. Entry Points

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


## 3. Assets

Assets are important resources within the application that must be protected against unauthorised access, disclosure, modification or destruction.

| ID | Asset | Why it matters | Impact if compromised | CIA affected |
|---|---|---|---|---|
| A1 | User credentials and password hashes | Protect user identities and account access. | Account takeover, impersonation and unauthorised access. | C, I |
| A2 | Session cookies and session records | Maintain authenticated user sessions. | Session hijacking, impersonation or disruption of active sessions. | C, I, A |
| A3 | Ticket titles and descriptions | May contain confidential employee information and internal IT issues. | Exposure of sensitive information, manipulation or loss of support requests. | C, I, A |
| A4 | Resolution notes | Contains technical information about IT issues and their solutions. | Disclosure of internal technical information, false resolutions or loss of troubleshooting records. | C, I, A |
| A5 | Ticket status | Maintains the correct ticket lifecycle. | Unauthorised closure, reopening or disruption of the ticket workflow. | I, A |
| A6 | Ticket assignments | Ensures tickets are handled by designated agents. | Exposure of tickets to unauthorised agents or disruption of support operations. | C, I, A |
| A7 | Ticket priority | Determines the urgency of support requests. | Manipulation of priorities and delays in resolving critical issues. | I, A |
| A8 | Audit logs | Provide accountability, security monitoring and incident investigation. | Concealment of malicious activities, exposure of logged information and loss of investigation evidence. | C, I, A |
| A9 | Django secret key | Supports Django's cryptographic signing mechanisms. | Forgery of signed data and compromise of security mechanisms that depend on the key. | C, I |
| A10 | SQLite database | Stores user accounts, tickets, permissions and session data. | Data theft, unauthorised modification, data loss or application failure. | C, I, A |
| A11 | Administrator accounts | Provide privileged access to administrative functions. | Unauthorised user management, data disclosure, ticket manipulation or service disruption. | C, I, A |
| A12 | User roles and permissions | Enforce role-based access control and privilege separation. | Privilege escalation, unauthorised access and denial of legitimate access. | C, I, A |
| A13 | Application source code | Defines application functionality and security controls. | Introduction of vulnerabilities, backdoors or malicious functionality. | I, A |
| A14 | Application configuration and environment variables | Control application behaviour and security settings. | Exposure of secrets, disabling of security controls or application failure. | C, I, A |
| A15 | Application availability | Ensures employees and agents can access IT support services. | Denial of service and disruption of ticket creation and resolution. | A |


## 4. Trust levels

Not every user in the application requires the same level of access. Trust levels are defined based on the responsibilities of each user and the resources they need to access. These levels follow the permission matrix and the principle of least privilege where users are granted only the permissions necessary to carry out their responsibilities.

| ID | Trust level | Description | Entry points |
|---|---|---|---|
| TL1 | Anonymous Visitor | An unauthenticated user who can access public entry points such as the login page but cannot access protected ticket information or administrative functions. | EP1, EP2, EP15, EP19 |
| TL2 | Employee | An authenticated user who can create tickets, view their own tickets, edit their own Open tickets, approve ticket closure and reopen their own Resolved tickets. Employees cannot access tickets belonging to other employees. | EP1–EP10, EP15, EP19 |
| TL3 | Agent | An authenticated user responsible for handling IT support requests. Agents can only access tickets assigned to them, update resolution notes and move tickets through permitted status transitions. | EP1–EP4, EP11–EP15, EP19 |
| TL4 | Administrator | A privileged user responsible for managing user accounts, viewing tickets, assigning tickets to agents, changing ticket priorities and removing duplicate tickets. Administrative access is intended to be limited to the responsibilities defined in the permission matrix. | EP1–EP4, EP15–EP17, EP19 |
| TL5 | Superuser | A highly privileged account with unrestricted access to Django's administrative functionality and model permissions, including group and permission management. Compromise of this account could affect the entire application. | EP1–EP4, EP15–EP19 |
| TL6 | Developer / System Operator | Has access beyond the web application, including the source code, database, environment variables, secret key and application configuration. Changes made at this level can bypass application-level security controls. | Infrastructure-level access outside the defined web entry points. |

Even though Employees and Agents are both authenticated users, their responsibilities and permissions are different. An Agent does not automatically get Employee permissions.

Authentication alone does not make a user trustworthy. Even an authenticated user may try to access restricted resources or perform actions outside their assigned role. For this reason, authorisation checks must be enforced on the server side rather than relying on restrictions within the user interface.

The entry points listed above represent the intended access for each trust level. Access to an entry point does not necessarily mean that every operation within it is allowed.