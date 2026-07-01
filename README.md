# authentication_using_flask
Built a Flask-based authentication system with separate login and registration pages, using session-based user validation and Jinja templating for dynamic error/success messages. Passwords are stored and verified against a SQLite database, with Flask's flash messaging used to give real-time feedback on invalid credentials or registration errors.

Machine Workshop – Login & Enquiry System

A Flask-based web application that combines a user authentication system (login/register) with a machine workshop enquiry form, backed by SQLite databases.


🚀 Features


User Registration with username/password
User Login with credential verification
Session handling using Flask's secret key
Machine workshop enquiry form (name, phone, email, service type, message)
Real-time feedback to users via Flask's flash messaging system
Two separate SQLite databases managed within a single Flask app



🛠️ Tech Stack


Backend: Python, Flask
Database: SQLite
Templating: Jinja2
Frontend: HTML, CSS



📚 What I Learned

1. Binding Two Databases in the Same Flask File

Learned how to configure and connect two separate SQLite databases within a single Flask application — one for storing user credentials (for login/registration) and another for storing enquiry submissions. This involved setting up separate database URIs/binds so both databases could be queried independently without conflicts, keeping user data and business data cleanly separated.

2. About the Secret Key

Understood the role of Flask's SECRET_KEY in securing the application. It's used to:


Sign session cookies so they can't be tampered with by the user's browser
Enable Flask's flash messaging system to work correctly
Keep user sessions (like "logged in" state) secure between requests


Without a secret key, Flask can't safely maintain sessions or trust that session data hasn't been modified client-side.

3. Querying Columns for Username & Password Verification

Learned how to write SQL queries to check submitted login credentials against the stored username and password columns in the database. This involved:


Fetching the row matching the entered username
Comparing the submitted password against the stored one
Returning appropriate flash messages depending on whether the match succeeded, the username didn't exist, or the password was incorrect


4. Implementing Flash Messages in HTML

Learned how to display Flask's flashed messages inside the HTML templates using Jinja2:

jinja{% with messages = get_flashed_messages() %}
  {% if messages %}
    {% for message in messages %}
      <p>{{ message }}</p>
    {% endfor %}
  {% endif %}
{% endwith %}

This allows the backend to send success/error feedback (like "Invalid password" or "Registration successful") directly to the user without needing JavaScript or a page redesign — the message just appears on page reload.


💡 Use Case

This project is a good starting point for any small business or service provider (like a workshop, repair shop, or local vendor) that needs:


A simple login/registration system to manage staff or admin access
A public-facing enquiry form for customers to submit service requests (e.g., CNC machining, welding, lathe work)
A lightweight backend to store and later export enquiries (e.g., to CSV) for follow-up, without needing a heavy CRM system


It can be extended into a small internal tool for workshops, garages, or fabrication units to track incoming customer enquiries alongside a basic authenticated admin panel.


📂 Project Structure

FLASK/
│
├── app.py                  # Main Flask application
├── instance/
│   ├── login.db             # Database for user login/registration
│   └── enquires.db          # Database for workshop enquiries
├── templates/
│   ├── app.html              # Workshop enquiry form
│   ├── login.html            # Login page
│   └── register.html         # Registration page
└── README.md


Flask automatically looks inside an instance/ folder for database files when you configure something like SQLALCHEMY_DATABASE_URI = 'sqlite:///login.db' — this keeps your .db files separate from your app code and templates.




▶️ How to Run

bashpip install flask
python app.py

Then visit http://127.0.0.1:5000/ in your browser.
