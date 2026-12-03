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


## 5. Data flow diagram

The Data Flow Diagram represents how data moves through the IT Helpdesk Ticketing System from the user's browser to the application and its data stores. It helps to identify where sensitive information is processed, where it is stored and where it crosses trust boundaries. These elements will later be used to identify potential threats using the STRIDE methodology.

### 5.1 DFD elements

| ID | Element | Type | Description |
|---|---|---|---|
| E1 | Anonymous Visitor / External Attacker | External entity | An unauthenticated user who can access public entry points and attempt authentication (TL1). |
| E2 | Employee | External entity | Creates and manages their own support tickets (TL2). |
| E3 | Agent | External entity | Handles assigned tickets and provides resolutions (TL3). |
| E4 | Administrator | External entity | Manages tickets, assignments, priorities and user accounts (TL4). |
| E5 | Superuser | External entity | Has unrestricted Django administrative permissions (TL5). |
| P1 | Authentication and Session Management | Process | Handles login, logout, session management and brute-force protection. |
| P2 | Role-Based Routing | Process | Identifies the user's role and redirects them to the appropriate section of the application. |
| P3 | Employee Ticket Handling | Process | Handles ticket creation, viewing, editing, closure approval and reopening. |
| P4 | Agent Ticket Handling | Process | Handles assigned tickets, resolution notes and permitted status changes. |
| P5 | Django Administration | Process | Handles ticket administration, user accounts, groups and permissions. |
| P6 | Audit Logging | Process | Records ticket activities and user actions for accountability and investigation. |
| DS1 | SQLite Database | Data store | Stores user accounts, password hashes, tickets, roles, permissions, session records and failed login records. |
| DS2 | Audit Log (audit.log) | Data store | Stores recorded ticket activities, user actions and timestamps. |
| DS3 | Environment Variables and Configuration | Data store | Holds the Django secret key, security settings and application configuration. |
| TB1 | Browser and Web Application | Trust boundary | Separates external users from the Django application. Incoming requests must be treated as untrusted. |
| TB2 | Web Application and Data Stores | Trust boundary | Separates application processes from stored data and configuration. Users should not have direct access to these resources. |
| TB3 | Privileged Administration | Trust boundary | Separates administrative functionality from standard application operations and requires additional permission checks. |

Note: Developers and system operators (TL6) have host-level access to the source code, database file, audit logs and application configuration. They are not represented as external entities in this DFD because their activities take place outside the application's normal request flow and external entities in a DFD interact with processes rather than directly with data stores. The risk of bypassing application-level security controls is addressed in the Trust Levels section and will be discussed further as a limitation of the system.

### 5.2 Data flows

| ID | From | To | Data | Crosses boundary? |
|---|---|---|---|---|
| F1 | E1–E5 | P1 | Username, password, session cookies and authentication requests. | Yes - TB1 |
| F2 | P1 | E1–E5 | Authentication results, session cookies, lockout and logout responses. | Yes - TB1 |
| F3 | P1 | DS1 | Authentication queries, session updates and failed login records. | Yes - TB2 |
| F4 | DS1 | P1 | User records, password hashes, session records and lockout information. | Yes - TB2 |
| F5 | E1–E5 | P2 | Navigation requests and session cookies. | Yes - TB1 |
| F6 | P2 | E1–E5 | Role-based redirects and access denial responses. | Yes - TB1 |
| F7 | E2 | P3 | Ticket IDs, titles, descriptions and ticket action requests. | Yes - TB1 |
| F8 | P3 | E2 | Ticket information, validation errors and operation results. | Yes - TB1 |
| F9 | P3 | DS1 | Ticket queries, new tickets and ticket updates. | Yes - TB2 |
| F10 | DS1 | P3 | Ticket records belonging to the authenticated employee. | Yes - TB2 |
| F11 | E3 | P4 | Ticket IDs, resolution notes and status change requests. | Yes - TB1 |
| F12 | P4 | E3 | Assigned ticket information, validation errors and operation results. | Yes - TB1 |
| F13 | P4 | DS1 | Assigned ticket queries, resolution notes and status updates. | Yes - TB2 |
| F14 | DS1 | P4 | Ticket records assigned to the authenticated agent. | Yes - TB2 |
| F15 | E4–E5 | P5 | Administrative requests, ticket assignments, priorities, user details and permission changes. | Yes - TB1, TB3 |
| F16 | P5 | E4–E5 | Administrative records and operation results. | Yes - TB1, TB3 |
| F17 | P5 | DS1 | Administrative queries and authorised changes to tickets, users and permissions. | Yes - TB2, TB3 |
| F18 | DS1 | P5 | Ticket records, user accounts, groups and permissions. | Yes - TB2, TB3 |
| F19 | P3, P4 | P6 | Ticket activity details, ticket IDs and usernames for audit logging. | No |
| F20 | P6 | DS2 | Audit log entries containing recorded activities and timestamps. | Yes - TB2 |
| F21 | DS3 | P1–P6 | Application configuration, security settings and required secrets. | Yes - TB2 |
| F22 | P2 | DS1 | User, session and role information queries. | Yes - TB2 |
| F23 | DS1 | P2 | User, session and role information. | Yes - TB2 |

Note: The application maintains two separate audit trails: Employee and Agent ticket activities are recorded in audit.log (DS2) through P6 while administrative additions, modifications and deletions performed through Django Admin are recorded using Django's built-in LogEntry model in the SQLite database (DS1) through F17.