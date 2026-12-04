## Authentication
To protect the system against unauthorized access, password attacks, credential theft and account being compromised.

### SR-01: Access only after login
  - **Category:** Authentication
  - **Requirement:** The system shall require user authentication in order to access all ticket pages
  - **Threat addressed:** Unauthorized access - where an unauthenticated user attempting to access tickets pages directly through URL to view ticket information without logging in
  - **Implementation:** Django's built in authentication system is used with @login_required applied to the ticket views. Unauthenticated users are redirected to the login page before they access the protected ticket functionality. A POST with a CSRF token and generic error message that does not reveal whether the user name exists to prevent user enumeration
  - **Verification:** When someone tries to access My Tickets, Create ticket and Ticket Detail page when logged out, the system redirects the user to login page. Once logged in with valid credentials, the user is be able to access the allowed ticket pages. Tried to login with incorrect credentials which displayed a generic error.
  - **Status:** Implemented, 100%

### SR-02: Secure Password Storage and Strength
  - **Category:** Authentication
  - **Requirement:** The system shall securely store user passwords using a one-way password hashing algorithm and implement password strength requirements.
  - **Threat addressed:** Weak passwords are vulnerable to guessing or brute force attacks. If the database is compromised, plaintext or poorly protected passwords will be compromised which allows attackers to access user accounts.
  - **Implementation:** Django's built in authentication system is used to hash passwords using PBKDF2 with SHA-256, with iteration count of 1500000 and a unique salt for each password instead of storing them in plaintext. Django's configured password validators will force the users to set passwords with minimum length, prevent common passwords, reject password that contains only numbers and check similarities to user's attributes.
  - **Verification:** Using the admin portal, verified that passwords are stored in hashes instead of plaintext in database. When attempted to create a user with weak password it rejected it. Created a user with strong passwords.
  - **Status:** Implemented, 100%

### SR-03: Brute Force Protection
  - **Category:** Authentication
  - **Requirement:** The system shall limit repeated unsuccessful login attempts where if the credentials are entered incorrectly 5 times there will be a cool off period of 30 minutes to prevent brute force attacks against user accounts. The lockout will be on the username + IP, so that the attacker does not lockout the real user.
  - **Threat addressed:** Attackers may repeatedly attempt to login using different passwords until they find the correct credentials potentially gaining unauthorized access to user accounts.
  - **Implementation:** implemented login attempt limits using django-axes which is a django compatible protection functionality. The system tracked login attempts and temporarily stoped further attempts after 5 attempts with cool off period of 30 minutes and it resets on successful login.
  - **Verification:** Attempted to login using incorrect credentials repeatedly. Confirmed if the system stops further login attempts after the configured limit of incorrect attempts. Confirmed that a legitimate user is able to login normally without being restricted. Verified that the restriction resets or expires according to the set policy.
  - **Status:** Implemented - 100%


## Authorization
Enforces Employee, Agent, and Admin permission matrix. This is the most important area for the ticketing system because tickets and their resolution details are private.

### SR-04: Employees Access Only Their Own Ticket
  - **Category:** Authorization
  - **Requirement:** The system shall restrict employees to viewing only tickets they have created and prevent access to other employees' tickets.
  - **Threat addressed:** Insecure Direct Object Reference (IDOR). An authenticated employee may manipulate the ticket ID in the URL to access another employee's ticket which may potentially expose sensitive ticket information and resolution details.
  - **Implementation:** The ticket detail view uses the authenticated user's ID as part of the database lookup restricting access to tickets created by that user. The My Tickets view gets tickets through the authenticated user's own ticket relationship making sure that employees see their own tickets only.
  - **Verification:** Access control was tested using different ticket IDs. Attempting to access another employee's ticket (ID 4) gave HTTP 404. Attempting to access a non existing ticket (ID 9999) gave the same HTTP 404 response, preventing the attacker from knowing another user's ticket exists or not. The employee's own ticket was successfully accessed.
  - **Status:** Implemented - 100%

### SR-05: Agents Access Only Tickets Assigned to Them
  - **Category:** Authorization
  - **Requirement:** The system shall restrict agents to viewing only tickets assigned to them and prevent access to tickets assigned to other agents.
  - **Threat addressed:** Insecure Direct Object Reference (IDOR). An agent may manipulate a ticket ID in the URL to access another agent's ticket which can potentially expose sensitive ticket information, employee details and resolution notes.
  - **Implementation:** The ticket detail view verifies that the authenticated agent is assigned to the requested ticket before granting the access. Ticket retrieval is restricted to tickets assigned to the logged in agent ensuring that agents cannot access tickets assigned to other agents by changing the ticket ID in the URL.
  - **Verification:** Attempted to access a ticket assigned to Agent B while authenticated as Agent A. Confirmed that the request returns HTTP 404. Attempted to access a non-existent ticket and confirm that it returns the same HTTP 404 response. Verified that Agent A can successfully access a ticket assigned to Agent A.
  - **Status:** Implemented - 100%

### SR-06: Role and Status Based Actions
  - **Category:** Authorization
  - **Requirement:** The system shall allow ticket actions and status changes only by authorised roles and when the ticket is in a valid status according to the defined workflow. Agents shall provide non-empty resolution notes before changing a ticket's status to Resolved.
  - **Threat addressed:** An unauthorized user may perform actions outside their assigned role or change ticket status to bypass the set workflow. For example an employee may attempt to force a ticket directly to Closed without it being Resolved or an agent may attempt to close a ticket themselves. Attackers may also submit forged POST requests directly to application endpoints to perform unauthorized actions even when the corresponding buttons are hidden in the interface.
  - **Implementation:** The system enforces role-based permissions, ticket ownership, assignment restrictions and valid status transitions on the server side before processing requests or saving changes. Unauthorised actions and invalid status transitions are rejected. Interface controls are displayed only to permitted users. The resolve_ticket() view also checks that resolution notes are not empty or whitespace-only before allowing a ticket to be marked as Resolved, preventing workflow bypass through direct POST requests.
  - **Verification:** Unauthorised actions were tested through direct POST requests, including an employee attempting to close an Open ticket and an agent attempting to close a ticket without employee approval. Resolution without notes was tested through both the user interface and direct server requests (Screenshots 26a and 26b). The automated test test_agent_cannot_resolve_ticket_without_resolution_notes verifies that the ticket remains In Progress when resolution is attempted without notes (Screenshot 32).
  - **Status:** Implemented - 100%


## Session Management
Session management is the process of securely keeping a user's authenticated session from login to logout. It protects against session hijacking and unauthorized access through controls such as secure cookies, session timeouts and proper session termination.

### SR-07: Secure Session Cookies
  - **Category:** Session Management
  - **Requirement:** The system shall protect session cookies against theft and misuse by setting up the HttpOnly, Secure and SameSite cookie attributes appropriately.
  - **Threat addressed:** Session hijacking through stolen session cookies. Attackers may exploit cross-site scripting (XSS) to access cookies, intercept cookies transmitted over unencrypted HTTP connections or exploit cross-site requests to misuse authenticated sessions.
  - **Implementation:** The system relies on Django's default session cookie settings, SESSION_COOKIE_HTTPONLY=True and SESSION_COOKIE_SAMESITE='Lax', to restrict JavaScript access to session cookies and reduce the risk of cross-site request abuse. The SESSION_COOKIE_SECURE and CSRF_COOKIE_SECURE settings are explicitly enabled when the DJANGO_HTTPS environment variable is set to True, ensuring that cookies are transmitted only over HTTPS. During local HTTP development, the Secure attribute remains disabled by design.
  - **Verification:** Used browser Developer Tools (F12) and navigate to Storage → Cookies. Inspected the sessionid and csrftoken cookies to verify their HttpOnly, Secure, and SameSite attributes. Ran python manage.py check --deploy before and after configuring the production cookie security settings. Compared the deployment warnings particularly those relating to secure session and CSRF cookies. The secure flag applies only in HTTPS deployment (DJANGO_HTTPS=True) and local HTTP testing runs without it which is by design
  - **Status:** Implemented - 100%

### SR-08: Session Lifetime and Termination
  - **Category:** Session Management
  - **Requirement:** The system shall enforce the session to expire after 30 minutes of inactivity, securely terminate sessions upon logout and generate a new session ID after successful authentication. The 30 minute idle timeout is within OWASP's recommended range for low risk applications.
  - **Threat addressed:** Sessions left active on shared or unattended computers may allow unauthorized access. Long lived stolen sessions can enable session hijacking while a failure to rotate session IDs during authentication may expose the application to session fixation attacks.
  - **Implementation:** Set Django's SESSION_COOKIE_AGE to 1800 seconds and SESSION_SAVE_EVERY_REQUEST was set to true so that the expiry is refreshed on each request which turns it into an idle timeout instead of a fixed one. Used Django's built-in logout functionality to invalidate the server side session and use Django's built in function to assign a new session ID automatically after the login to prevent session fixation.
  - **Verification:** Inspected the session expiry date in browser storage before and after changing the session timeout. Compared the session ID before and after login to verify session rotation. Logged out and attempted to access a protected ticket page using the previous session to confirm that access is denied.
  - **Status:** Implemented - 100%


## Data Validation and Injection
Data validation ensures that all user input is checked for correctness, format and length before being processed or stored by the application. Injection protection prevents malicious input from changing the database queries or application behaviour helping to protect against attacks like SQL injection, mass assignment and cross site scripting.

### SR-09: Input Validation and Mass-Assignment Protection
  - **Category:** Data Validation and Injection
  - **Requirement:** The system shall check all user provided input and restrict submitted fields to authorized attributes to prevent incomplete data and unauthorized change of ticket information.
  - **Threat addressed:** Incomplete, empty or a big input may cause unexpected application behaviour or compromise data integrity. Mass assignment attacks may allow users to submit extra fields such as status or created_by to change ticket properties they are not meant to change.
  - **Implementation:**  The system used Django ModelForms to check submitted ticket data and accepts only the allowed title and description fields. The ticket creation view assigned created_by using the authenticated user instead of accepting it from the submitted form. The ticket model defines a maximum title length and fixed choices for status and priority. A maximum description length was introduced to stop very large submissions.
  - **Verification:** Submitted a ticket with an empty title and confirm that validation rejects it. Created a valid ticket and verify that the server assigns the correct creator and default values that is Open status and Medium priority. Attempted to submit unauthorized fields such as status and created_by and confirm that they cannot override server controlled values. Tested an excessively long description after implementing its length restriction to 2000 characters.
  - **Status:** Implemented - 100%

### SR-10: Injection Prevention (XSS and SQL Injection)
  - **Category:** Data Validation and Injection
  - **Requirement:** The system shall prevent cross-site scripting (XSS) and SQL injection by safely handling user input and ensuring that submitted data cannot execute unauthorized scripts or manipulate database queries.
  - **Threat addressed:** Stored XSS through ticket fields may allow attackers to inject malicious scripts that execute when other users view ticket information. SQL injection through user input may allow attackers to manipulate database queries to access, modify or delete unauthorized information.
  - **Implementation:** An XSS payload was submitted through a ticket field and successfully displayed as escaped text rather than executing as JavaScript. The escaped content was also confirmed in the page source and Django Admin. SQL injection verification was performed by submitting a payload such as ' OR '1'='1 in the ticket title and confirming that it was stored and displayed as ordinary text without causing database errors or manipulating queries. Additional SQL injection tests were performed against the login form Test 31a which returned a generic authentication failure without allowing unauthorised access and the ticket URL Test 31b, where non-integer ticket IDs were rejected with an HTTP 404 response.
  - **Verification:** An XSS payload (<script>alert(1)</script>) was submitted through a ticket field and displayed as escaped text rather than executing as JavaScript. The escaped content was also confirmed in the page source and Django Admin. The automated test test_script_in_a_title_is_shown_escaped provides additional verification (Screenshot 32). SQL injection was tested by submitting the payload ' OR '1'='1' -- through the login form, which returned a generic authentication failure without allowing unauthorised access (Screenshot 31a). SQL injection was also attempted through the ticket URL, where the integer URL converter rejected non-numeric ticket identifiers with an HTTP 404 response (Screenshot 31b debug_off). Additionally, an SQL injection payload submitted through the ticket title was stored and displayed as ordinary text without manipulating database queries (Screenshot 31c).
  - **Status:** Implemented - 100%


## Logging and Accountability

Logging and accountability make sure that significant user activities and administrative actions are recorded and can be traced back to the responsible user. This supports security monitoring, incident investigation and the detection of unauthorised activities while reducing the risk of repudiation.

### SR-11: Audit Logging
  - **Category:** Logging and Accountability
  - **Requirement:** The system shall maintain audit logs of significant ticket activities and administrative actions, recording the responsible user, action performed, affected record and timestamp. The custom audit logger shall exclude ticket titles, descriptions, resolution notes and passwords to record only essential identifiers and activity details to support data minimisation and reduce the risk of log injection.
  - **Threat addressed:** Repudiation where an employee, agent or administrator may deny performing an action such as modifying, resolving or deleting a ticket. Without audit records identifying the responsible user and investigating unauthorised activities becomes difficult.
  - **Implementation:** Python's built-in logging functionality was configured in Django's settings.py using a dedicated audit logger at the INFO level. Ticket creation, editing, resolution note updates, status changes, closure approval and reopening are recorded in logs/audit.log along with the timestamp, ticket ID and authenticated username. Log messages use %s placeholders rather than f-strings to separate the message template from dynamic values and allow deferred string formatting. Only essential identifiers are recorded, avoiding unnecessary exposure of sensitive ticket content and reducing the risk of log injection. Administrative additions, modifications and deletions are recorded separately through Django Admin's built in LogEntry mechanism in the database.
  - **Verification:** Ticket activities were performed using authenticated user accounts, and the audit log file was inspected to verify that the corresponding actions, timestamps, ticket IDs and usernames were recorded as shown in Screenshot 25. Administrative logging was verified through Django Admin's ticket change history which recorded ticket status and assignment changes along with the responsible administrator and the date and time of each action.
  - **Status:** Implemented - 100%


## Configuration and Error Handling

Secure configuration and error handling reduce the application's exposure to attacks by protecting sensitive configuration values, enforcing secure defaults and preventing internal system information from being disclosed to users.

### SR-12: Secure Configuration and Error Handling
  - **Category:** Configuration and Error Handling
  - **Requirement:** The system shall enforce secure configuration defaults in production, prevent internal application details from being exposed through error messages and store sensitive configuration values outside the source code. HTTPS and associated security controls shall be enabled in production.
  - **Threat addressed:** Information disclosure through detailed error pages that reveal application internals, file paths, URL patterns and configuration details. Exposure of the Django secret key could also compromise cryptographic signing mechanisms, potentially enabling the forgery of signed session data or authentication-related tokens depending on the application's configuration.
  - **Implementation:** The DEBUG setting is controlled through the DJANGO_DEBUG environment variable and defaults to False. Django's SECRET_KEY is retrieved from the DJANGO_SECRET_KEY environment variable instead of being hardcoded in the source code. Custom 403, 404 and 500 error templates provide generic error messages without exposing internal application details. The ALLOWED_HOSTS setting restricts accepted hostnames, while the DJANGO_HTTPS environment variable controls HTTPS redirection, secure cookie attributes and HTTP Strict Transport Security (HSTS).
  - **Verification:** Django's python manage.py check --deploy command was executed before and after applying security configuration changes to compare deployment warnings (Screenshots 19 and 21). Custom 403 and 404 error responses were verified with debugging disabled (Screenshots 20, 23 and 24). The difference between detailed and generic error responses was demonstrated using the same invalid URL with debugging enabled and disabled (Screenshots 31b debug_on and debug_off). The custom 500 error template was implemented but was not explicitly tested. Secret key rotation was verified using a StartsWith check, which returned False, confirming that the current key no longer begins with the previously exposed key prefix.
  - **Status:** Implemented - 100%
