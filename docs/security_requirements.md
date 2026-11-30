## Authentication
To protect the system against unauthorized access, password attacks, credential theft and account being compromised.

### SR-01: Access only after login
  - **Category:** Authentication
  - **Requirement:** The system shall require user authentication in order to access all ticket pages
  - **Threat addressed:** Unauthorized access - where an unauthenticated user attempting to access tickets pages directly through URL to view ticket information without logging in
  - **Implementation:** Django's built in authentication system is used with @login_required applied to the ticket views. Unauthenticated users are redirected to the login page before they access the protected ticket functionality. A POST with a CSRF token and generic error message that does not reveal whether the user name exits to prevent user enumeration
  - **Verification:** When someone tries to access My Tickets, Create ticket and Ticket Detail page when logged out, the system redirects the user to login page. Once logged in with valid credentials, the user is be able to access the allowed ticket pages. Tried to login with incorrect credentials which displayed a generic error.
  - **Status:** Implemented, 100%

### SR-02: Secure Password Storage and Strength
  - **Category:** Authentication
  - **Requirement:** The system shall securely store user passwords using a one-way password hashing algorithm and implement password strength requirements.
  - **Threat addressed:** Weak passwords are vulnerable to guessing or brute force attacks. If the database is compromised, plaintext or poorly protected passwords will be compromised which allows attackers to access user accounts.
  - **Implementation:** Django's built in authentication system is used to hash passwords using PBKDF2 with SHA-256, with iteration count of 1500000 and a unique salt for each password instead of storing them in plaintext. Django's configured password validators will force the users to set passwords with minimum length, prevent common passwords, reject password that contains only numbers and check similarities to user's attributes.
  - **Verification:** Using the admin portal, verified that passwords are stored in hashes insted of plaintext in database. When attempted to create a user with weak password it rejected it. Created a user with strong passwords.
  - **Status:** Implemented, 100%

### SR-03: Brute Force Protection
  - **Category:** Authentication
  - **Requirement:** The system shall limit repeated unsuccessful login attempts where if the credentials are entered incorrectly 5 times there will be a cool off period of 30 minutes to prevent brute force attacks against user accounts. The lockout will be on the username + IP, so that the attacker does not lockout the real user.
  - **Threat addressed:** Attackers may repeatedly attempt to login using different passwords until they find the correct credentials potentially gaining unauthorized access to user accounts.
  - **Implementation:** implement login attempt limits using django-axes which is a django compatible protection functionality. The system will track login attempts and temporarily stop further attempts after a set number of attempts
  - **Verification:** Attempt to login using incorrect credentials repeatedly. Confirm if the system stops further login attempts after the configured limit of incorrect attempts. Confirm that a legitimate user is able to login normally without being restricted. Verify that the restriction resets or expires according to the set policy.
  - **Status:** Planned - 0%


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
  - **Implementation:** The ticket detail view shall verify that the authenticated agent is assigned to the requested ticket before granting the access. Ticket retrieval shall be restricted to tickets assigned to the logged in agent ensuring that agents cannot access tickets assigned to other agents by changing the ticket ID in the URL.
  - **Verification:** Attempt to access a ticket assigned to Agent B while authenticated as Agent A. Confirm that the request returns HTTP 404. Attempt to access a non-existent ticket and confirm that it returns the same HTTP 404 response. Verify that Agent A can successfully access a ticket assigned to Agent A.
  - **Status:** planned - 0%

### SR-06: Role and Status Based Actions
  - **Category:** Authorization
  - **Requirement:** The system shall allow ticket actions and status changes only to authorized roles and when the ticket is in a valid status according to the defined workflow.
  - **Threat addressed:** An unauthorized user may perform actions outside their assigned role or change ticket status to bypass the set workflow. For example an employee may attempt to force a ticket directly to Closed without it being Resolved or an agent may attempt to close a ticket themselves. Attackers may also submit forged POST requests directly to application endpoints to perform unauthorized actions even when the corresponding buttons are hidden in the interface.
  - **Implementation:** The system shall enforce role based permissions, ticket ownership or assignment restrictions and valid status change rules on the server side before processing it or saving any changes to the ticket. Unauthorized actions and incorrect changes shall be rejected. Interface controls shall be displayed only to permitted users.
  - **Verification:** Attempt unauthorized actions through direct POST requests including an employee attempting to close an Open ticket directly and an agent attempting to close a ticket without an employee approval. Confirm that the server rejects both requests and that the ticket status remains unchanged. Verify that valid role-authorized changes are accepted.
  - **Status:** Planned - 0%