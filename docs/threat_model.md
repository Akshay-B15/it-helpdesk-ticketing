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


## 6. STRIDE threat analysis

The STRIDE methodology is used to identify potential security threats within the IT Helpdesk Ticketing System based on the entry points, assets, data flows and trust boundaries identified in the previous sections. Each threat is examined to understand how it could occur, what impact it could have on the application and which security controls could help mitigate it. This approach also helps establish a clear link between the identified threats and the application's security requirements.

### 6.1 Risk rating

Risk is calculated as Likelihood × Impact, with both factors rated as Low (1), Medium (2) or High (3). This approach was chosen over DREAD because it provides a simpler and more consistent risk assessment method appropriate to the size and scope of the application.

| Likelihood ↓ / Impact → | Low | Medium | High |
|---|---|---|---|
| **High** | Medium(3) | High(6) | High(9) |
| **Medium** | Low(2) | Medium(4) | High(6) |
| **Low** | Low(1) | Low(2) | Medium(3) |

Risk thresholds: Scores of 1–2 are classified as Low, 3–4 as Medium and 6–9 as High.

Likelihood criteria: High (3) indicates threats that are easily attempted through accessible application endpoints, Medium (2) indicates threats that require authentication or specific conditions and Low (1) indicates threats that require privileged access, specialised knowledge or significant prerequisites.

Impact criteria: High (3) indicates significant damage to the entire application, sensitive data or multiple users, Medium (2) indicates limited compromise of ticket information or disruption to individual users and Low (1) indicates minor inconvenience or disruption without significant loss of confidentiality, integrity or availability.

### 6.2 Threat analysis

The threats identified using the STRIDE methodology are categorised and assessed based on the previously defined risk rating criteria. Each threat is mapped to the relevant DFD elements, security requirements and mitigation controls, with supporting evidence from the application's implementation and security testing.

The Risk column represents the inherent risk before mitigation, while the Status column indicates how the identified threat has been addressed through security controls.

#### 6.2.1 Spoofing (S)

Spoofing occurs when an attacker impersonates a legitimate user to gain unauthorised access to the application or its protected resources.

| Threat ID | Element / Flow | Threat | Mitigation | Evidence | Risk | Status |
|---|---|---|---|---|---|---|
| S1 | E1, P1, F1, TB1 | An attacker attempts to impersonate legitimate users, including privileged accounts, through brute-force or password guessing attacks. | Password strength validation (SR-02) and username-and-IP-based lockout after five failed attempts for 30 minutes (SR-03). | AUTH_PASSWORD_VALIDATORS and AXES_* settings in settings.py. Manual tests: Screenshots 02, 15, 16, 34. | High (3 × 3 = 9) | Mitigated |
| S2 | P1, DS1, F4 | An attacker obtains stored password hashes and attempts to crack them to recover credentials and log in as legitimate users, including privileged accounts. | Salted PBKDF2-SHA256 password hashing and password strength validation (SR-02). These controls increase the difficulty of offline password cracking but do not prevent it entirely. | Django password hashing and AUTH_PASSWORD_VALIDATORS. Manual tests: Screenshots 33, 34. | Medium (1 × 3 = 3) | Partially mitigated |
| S3 | P1, P2, F1, F2, F5, TB1 | An attacker steals or reuses a valid session cookie to impersonate an authenticated user, potentially gaining privileged access. | HttpOnly, SameSite and HTTPS-dependent Secure cookie attributes (SR-07), session rotation, inactivity timeout and session invalidation upon logout (SR-08). Django template auto-escaping reduces the risk of XSS-based session compromise (SR-10). | SESSION_COOKIE_SECURE, SESSION_COOKIE_AGE and SESSION_SAVE_EVERY_REQUEST in settings.py. Screenshots 17 and 18 for session expiry and timeout; 19 and 21 for deployment checks. Session rotation and invalidation rely on Django's built-in authentication behaviour. | High (2 × 3 = 6) | Mitigated(HTTPS deployment) |

#### 6.2.2 Tampering (T)

Tampering involves the unauthorised modification of application data, submitted requests or stored records, compromising the integrity of the ticketing system.

| Threat ID | Element / Flow | Threat | Mitigation | Evidence | Risk | Status |
|---|---|---|---|---|---|---|
| T1 | E2, P3, F7, F9, DS1, TB1, E3, P4, F11 | An employee or agent modifies submitted form data by including unauthorised fields such as created_by, status or priority to manipulate ticket ownership or properties. | Django ModelForms restrict accepted fields to authorised attributes. Ticket ownership is assigned server-side using the authenticated user (SR-09). | TicketForm in forms.py and create_ticket() in views.py. Manual tests: Screenshots 30a, 30b, 30c. Automated test: test_extra_fields_are_ignored. Screenshot 32. | Medium (2 × 2 = 4) | Mitigated |
| T2 | E2, E3, P3, P4, F7, F9, F11, F13, DS1, TB1 | An authenticated employee or agent manipulates requests to bypass the ticket workflow, perform unauthorised status changes or resolve tickets without resolution notes. | Server-side role, ownership, assignment and status validation. State-changing workflow actions require POST requests, and resolution requires non-empty resolution notes (SR-06). | views.py. Manual tests: Screenshots 07, 08, 26a, 26b. Automated tests: test_approve_rejects_get_requests and test_agent_cannot_resolve_ticket_without_resolution_notes. Screenshot 32. | Medium (2 × 2 = 4) | Mitigated |
| T3 | E1, E2, E3, P1, P3, P4, F1, F7, F11, DS1, TB1, TB2 | An attacker submits malicious SQL input to manipulate database queries and potentially modify or delete ticket records or user account information across the application. | Django ORM uses parameterised queries to separate user input from SQL instructions. Integer URL converters reject non-numeric ticket identifiers (SR-10). | ORM queries in views.py and integer URL converters. Manual tests: Screenshots 31a, 31b (debug_off), 31c. | High (3 × 3 = 9) | Mitigated |
| T4 | E2, P3, F7, F9, DS1, TB1 | An authenticated employee manipulates the ticket ID in the edit endpoint to modify another employee's ticket title or description through an IDOR vulnerability. | The edit_ticket() view restricts database lookups to tickets owned by the authenticated employee and tickets with Open status. Unauthorised requests return HTTP 404 (SR-04, SR-06). | edit_ticket() in views.py, specifically the created_by=request.user and status='open' lookup conditions. Supporting IDOR test: test_employee_cannot_view_other_employee_ticket. Screenshot 32. | Medium (2 × 2 = 4) | Mitigated |

#### 6.2.3 Repudiation (R)

Repudiation occurs when users deny performing actions within the application and there is insufficient evidence to establish accountability. Audit logging helps address this threat by maintaining records of significant user and administrative activities.

| Threat ID | Element / Flow | Threat | Mitigation | Evidence | Risk | Status |
|---|---|---|---|---|---|---|
| R1 | E2, E3, P3, P4, P6, F19, F20, DS2 | An employee or agent denies creating, modifying, resolving, approving or reopening a ticket, making it difficult to establish responsibility for the action. | A dedicated audit logger records significant ticket activities with timestamps, ticket IDs, authenticated usernames and actions performed (SR-11). It also relies on authentication controls (SR-02, SR-03) | audit_logger.info() calls in views.py and LOGGING configuration in settings.py. Manual verification: Screenshot 25. | Medium (2 × 2 = 4) | Mitigated |
| R2 | E4, E5, P5, F15, F17, DS1, TB3 | An administrator or superuser denies performing administrative actions such as changing ticket assignments, deleting records or modifying user permissions, potentially affecting multiple users. | Django Admin's built-in LogEntry mechanism records administrative additions, modifications and deletions with the responsible user, timestamp and affected record (SR-11). | Django Admin's built-in logging mechanism. Manual verification: administrative ticket change history (Screenshot 35) | High (2 × 3 = 6) | Mitigated |
| R3 | DS1, DS2, TB2 | An attacker with privileged system or database access (TL6) modifies or deletes audit records to conceal unauthorised activities and prevent accountability. | Audit records are maintained in a dedicated log file and Django Admin's database-backed logging mechanism; however, dedicated log integrity protection has not been implemented. The risk is accepted within the current project scope due to its low likelihood, as exploitation requires privileged host or database access (TL6). Future improvements include off-server log storage and append-only logging to reduce the risk of unauthorised modification or deletion. | logging.FileHandler configuration in settings.py and Django Admin's LogEntry mechanism. No dedicated log tampering verification. | Medium (1 × 3 = 3) | Accepted |
| R4 | E1–E5, P1, F1, F3, DS1, TB1, TB2 | A user denies performing authentication activities, including successful logins, failed login attempts or logouts, making it difficult to reconstruct authentication activity during a security investigation. | django-axes maintains database-backed records of failed authentication attempts, successful logins and explicit logouts (SR-03, SR-11). However, session expiry due to inactivity does not generate an explicit logout record. Additionally, authentication records are stored in DS1 and remain vulnerable to tampering by users with privileged database access, as identified in R3. | AXES_* configuration in settings.py and django-axes database models. Manual verification: Screenshots 15, 16 and 36. | Medium (2 × 2 = 4) | Mitigated |

#### 6.2.4 Information Disclosure (I)

Information disclosure occurs when sensitive information is exposed to individuals who are not authorised to access it. Within the ticketing system, this includes unauthorised access to ticket information, sensitive configuration values, authentication data and internal application details.

| Threat ID | Element / Flow | Threat | Mitigation | Evidence | Risk | Status |
|---|---|---|---|---|---|---|
| I1 | E2, E3, P3, P4, F8, F10, F12, F14, DS1 | An authenticated employee or agent manipulates ticket IDs in URLs to access another user's ticket information, potentially exposing sensitive information across multiple tickets through IDOR. | Database queries restrict employees to tickets they created and agents to tickets assigned to them. Unauthorised requests return HTTP 404 without confirming whether the requested ticket exists (SR-04, SR-05). | Ownership and assignment checks in views.py. Screenshots 20, 29 and 32. Automated tests: test_employee_cannot_view_other_employee_ticket and test_one_agent_cannot_access_another_agent_pages. | High (2 × 3 = 6) | Mitigated |
| I2 | P1–P5, F2, F8, F12, F16, TB1, E1 | An attacker deliberately triggers application errors to obtain internal information such as URL patterns, file paths, stack traces and configuration details, which could assist further attacks. | DEBUG defaults to False and is controlled through an environment variable. Custom 403, 404 and 500 error templates provide generic responses without exposing internal application details (SR-12). | DEBUG configuration in settings.py. Screenshots 20, 23, 24 and 31b (debug_on and debug_off). | High (3 × 2 = 6) | Mitigated (production configuration) |
| I3 | DS3, F21 | An attacker obtains the Django secret key through exposed source code, Git history or insecure configuration storage, potentially compromising the application's cryptographic signing mechanisms. | The previously exposed secret key was rotated, and the replacement key is retrieved through the DJANGO_SECRET_KEY environment variable rather than being stored in source code (SR-12). The historical exposure remains, but rotation reduces the risk associated with the old key. | SECRET_KEY configuration in settings.py, documented key exposure incident and StartsWith verification returning False following rotation. | High (3 × 3 = 9) | Partially mitigated |
| I4 | DS1, TB2 | An attacker with privileged host access copies the SQLite database file, exposing ticket information, user records, password hashes, session records and audit information. | Password hashing provides limited protection for stored credentials (SR-02), but the database itself is not encrypted. The risk is accepted within the current project scope due to the requirement for privileged host access (TL6). Future improvements include restricted filesystem permissions, database encryption at rest and encrypted backups. | SQLite database configuration in settings.py. No dedicated database encryption or filesystem access control verification. | Medium (1 × 3 = 3) | Risk accepted |
| I5 | P1, P2, F1, F2, F5, TB1 | An attacker intercepts session cookies transmitted over unencrypted HTTP connections, exposing authentication information that could subsequently be used for session hijacking. | HTTPS redirection, Secure cookie attributes and HSTS are enabled when DJANGO_HTTPS=True (SR-07, SR-12). See S3 for the associated impersonation threat. | HTTPS configuration in settings.py. Screenshots 19 and 21 showing deployment checks. | High (2 × 3 = 6) | Mitigated (HTTPS deployment) |

#### 6.2.5 Denial of Service (D)

Denial of Service occurs when an attacker disrupts the availability of an application or prevents legitimate users from accessing its services. Within the ticketing system, this may involve authentication abuse, excessive requests, oversized inputs or exhaustion of system resources.

| Threat ID | Element / Flow | Threat | Mitigation | Evidence | Risk | Status |
|---|---|---|---|---|---|---|
| D1 | E1, P1, F1, F3, DS1, TB1 | An attacker deliberately submits incorrect passwords using a legitimate user's username to trigger an account lockout and prevent the user from accessing the application. | Django-axes applies lockouts based on the combination of username and IP address rather than the username alone, allowing legitimate users connecting from a different IP address to authenticate (SR-03). Users sharing the attacker's IP address may still be affected. | AXES_LOCKOUT_PARAMETERS, AXES_FAILURE_LIMIT and AXES_COOLOFF_TIME in settings.py. Manual tests: Screenshots 15 and 16. | High (3 × 2 = 6) | Partially mitigated |
| D2 | E1, P1, P2, F1, F5, TB1 | An attacker floods authentication or other application endpoints with excessive requests, consuming processing resources and potentially making the application unavailable to legitimate users. | Django-axes restricts repeated failed authentication attempts per username and IP combination (SR-03). However, general request rate limiting is not implemented, and attackers using multiple IP addresses may bypass individual lockouts. Future improvements include application-wide rate limiting and a reverse proxy or Web Application Firewall (WAF). | AXES_* configuration in settings.py. Screenshots 15 and 16 demonstrate authentication lockout, but no dedicated request flooding or load testing has been performed. | High (3 × 3 = 9) | Partially mitigated |
| D3 | E2, E3, P3, P4, F7, F11, DS1 | An authenticated employee or agent submits excessively large ticket descriptions or resolution notes to consume application processing resources or database storage. | Django ModelForms enforce a server-side maximum length of 2,000 characters for ticket descriptions and resolution notes (SR-09). Django's default DATA_UPLOAD_MAX_MEMORY_SIZE setting of 2.5 MB provides additional protection against oversized request data before form validation, excluding file upload data. | max_length=2000 in TicketForm and ResolutionNotesForm in forms.py. Screenshot 22 provides supporting evidence of description length restriction. The request-size limit relies on Django's framework default and has not been explicitly tested. | Medium (2 × 2 = 4) | Mitigated |
| D4 | E2, P3, P6, F9, F19, F20, DS1, DS2 | An authenticated user repeatedly creates tickets, causing uncontrolled database and audit log growth that could eventually exhaust available disk space and disrupt application availability. | No dedicated ticket creation quotas or audit log rotation mechanisms are implemented. The risk is accepted within the current project scope, considering that ticket creation requires authentication and storage exhaustion requires sustained activity. Future improvements include per-user ticket creation limits, log rotation, retention policies and disk usage monitoring. | create_ticket() in views.py and logging.FileHandler configuration in settings.py. No dedicated storage exhaustion testing. | High (2 × 3 = 6) | Risk accepted |

#### 6.2.6 Elevation of Privilege (E)

Elevation of privilege occurs when a user gains permissions or performs actions beyond their authorised access level. Within the ticketing system, this includes bypassing role-based access controls, obtaining administrative privileges and exploiting vulnerabilities to perform actions under another user's authority.

| Threat ID | Element / Flow | Threat | Mitigation | Evidence | Risk | Status |
|---|---|---|---|---|---|---|
| E1 | 	E2, E3, P2, P3, P4, F5, F7, F11, TB1 | An employee attempts to access agent-specific pages or perform agent actions by directly requesting restricted URLs, or an agent attempts to access employee-specific functionality. | Server-side role verification using is_employee(), is_agent() and @user_passes_test restricts functionality to authorised roles. Unauthorised role access returns HTTP 403 (SR-06). | Role checks in views.py. Screenshots 11, 14 and 24. Automated test: test_employee_cannot_access_agent_pages. Screenshot 32. | High (2 × 3 = 6) | Mitigated |
| E2 | E2, E3, P5, F15, TB3 | A non-staff user attempts to access Django Admin directly through the /admin/ endpoint to obtain administrative functionality and access restricted records. | Django Admin requires an authenticated, active user with staff status. Additional model-level permissions restrict administrative operations (SR-01, SR-06). | Django Admin's built-in access control mechanism. Manual verification: Screenshot 03. | High (3 × 3 = 9) | Mitigated |
| E3 | E4, P5, F15, F17, DS1, TB3 | An administrator with user modification permissions abuses these permissions to grant themselves or another account superuser privileges, additional group memberships or elevated permissions. | The risk is accepted within the current project scope because exploitation requires an existing administrative account with user modification permissions. Future improvements include restricting user management permissions and implementing a custom UserAdmin that prevents non-superusers from granting elevated privileges. | Django Admin permission configuration. Screenshots 05 and 06 demonstrate the administrative permissions and privilege escalation risk. No dedicated SR currently addresses this limitation. | Medium (1 × 3 = 3) | Accepted |
| E4 | E2, P3, P4, P5, F7, F8, F12, F16, DS1, TB1 | An employee stores a malicious script within a ticket field that executes when an agent or administrator views the ticket, potentially allowing actions to be performed using the victim's privileges. | Django template auto-escaping prevents user-submitted HTML and JavaScript from being interpreted as executable content. Unsafe template filters such as safe are avoided (SR-10). | Automated test: test_script_in_a_title_is_shown_escaped. Screenshot 32. Manual XSS verification documented under SR-10. | High (3 × 3 = 9) | Mitigated |
| E5 | E4, P5, F15, TB1, TB3 | A malicious external website causes an authenticated administrator's browser to submit unauthorised requests, potentially modifying tickets or user permissions using the administrator's active session. | Django's CsrfViewMiddleware validates CSRF tokens on protected requests. POST forms include CSRF tokens, while SameSite cookie attributes provide additional protection against cross-site requests (SR-01, SR-07). | CsrfViewMiddleware in settings.py, Django's built-in CSRF protection and csrfmiddlewaretoken visible in Screenshots 30a and 30c. | High (2 × 3 = 6) | Mitigated |


## 7. Abuse cases

Abuse cases describe scenarios in which an attacker or malicious user intentionally misuses the application's functionality to compromise its confidentiality, integrity or availability. Each abuse case is mapped to the relevant STRIDE threats identified in Section 6, demonstrating how these threats could be exploited within the ticketing system.

### AC-01: Brute-Force Authentication Attack

| Field | Detail |
|---|---|
| Misuser | Anonymous attacker (E1 – TL1) |
| Goal | Obtain unauthorised access to a legitimate user's account. |
| Attack steps | 1. Access the login page. 2. Submit repeated password guesses against a target username. 3. Continue submitting password guesses in an attempt to discover the correct password and gain unauthorised access. |
| Related threats | S1, D1, D2 |
| Countermeasures | Django password validators, secure password hashing and django-axes lockout after five failed authentication attempts per username and IP combination (SR-02, SR-03). |
| Outcome | Repeated failed authentication attempts from the same username and IP combination trigger a 30-minute lockout, preventing further authentication attempts during this period (Screenshots 15 and 16). Distributed authentication attacks remain a residual risk. |

### AC-02: Unauthorised Access to Another Employee's Ticket

| Field | Detail |
|---|---|
| Misuser | Malicious employee (E2 – TL2) |
| Goal | Access or modify confidential ticket information belonging to another employee. |
| Attack steps | 1. Authenticate using a valid employee account. 2. Access an existing ticket. 3. Modify the ticket ID in the URL to reference another employee's ticket. 4. Attempt to view or edit the ticket. |
| Related threats | I1, T4 |
| Countermeasures | Server-side ownership verification using get_object_or_404() restricts ticket retrieval and modification to tickets created by the authenticated employee. Editing additionally requires the ticket to be in the Open status (SR-04, SR-06). |
| Outcome | Manual testing demonstrated that accessing another employee's ticket (ID 4) and a non-existent ticket (ID 9999) returned the same HTTP 404 response, preventing unauthorised access without disclosing ticket existence (Screenshot 20). The automated test test_employee_cannot_view_other_employee_ticket provides additional verification (Screenshot 32). Unauthorised editing is prevented by the same ownership restriction in edit_ticket(); however, direct testing of the edit endpoint has not been performed. |

### AC-03: Ticket Resolution Workflow Bypass

| Field | Detail |
|---|---|
| Misuser | Dishonest agent (E3 – TL3) |
| Goal | Mark an assigned ticket as Resolved without providing resolution notes or close it without employee approval. |
| Attack steps | 1. Authenticate using a valid agent account. 2. Access an assigned ticket that is In Progress. 3. Attempt to resolve the ticket without providing resolution notes through a direct POST request. 4. Attempt to access the employee's closure approval endpoint. |
| Related threats | T2, E1 |
| Countermeasures | Server-side role verification, assignment checks, status validation and mandatory non-empty resolution notes before resolution (SR-05, SR-06). The approve_ticket() view uses the is_employee() role check to restrict closure approval to authorised employees. |
| Outcome | The interface prevents resolution without notes, and direct POST requests attempting to bypass this restriction are rejected by the server (Screenshots 26a and 26b). The automated test test_agent_cannot_resolve_ticket_without_resolution_notes confirms that the ticket remains In Progress (Screenshot 32). Manual testing demonstrated that an agent accessing an employee-specific page receives an HTTP 403 response (Screenshot 14). The closure approval endpoint uses the same server-side role verification mechanism, although this specific endpoint has not been directly tested against an agent account. |

### AC-04: Administrative Privilege Escalation

| Field | Detail |
|---|---|
| Misuser | Rogue administrator (E4 – TL4) |
| Goal | Obtain superuser privileges and unrestricted administrative access. |
| Attack steps | 1. Authenticate using an administrator account with user modification permissions. 2. Access Django Admin's user management functionality. 3. Modify account privileges to obtain superuser status. 4. Attempt to access functionality reserved for superusers. |
| Related threats | E3, R2 |
| Countermeasures | Existing authentication and administrative permission checks restrict access to user management. However, dedicated restrictions preventing administrators with user modification permissions from granting elevated privileges have not been implemented. Django Admin's built-in LogEntry mechanism provides accountability by recording administrative changes (SR-11). |
| Outcome | Testing demonstrated that an administrator with user modification permissions could escalate account privileges (Screenshots 05 and 06). Although privilege escalation is not prevented, the administrative change would be recorded through Django Admin's LogEntry mechanism, supporting subsequent detection and investigation (R2, Screenshot 35). The risk is accepted as a known limitation within the current project scope. Future improvements include restricting user management permissions and implementing a custom UserAdmin to prevent unauthorised privilege escalation. |