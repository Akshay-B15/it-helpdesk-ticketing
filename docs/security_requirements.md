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

### SR-02: Brute Force Protection
  - **Category:** 
  - **Requirement:** 
  - **Threat addressed:** 
  - **Implementation:** 
  - **Verification:** 
  - **Status:** 