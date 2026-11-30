# VoteHub – Online Voting Management System

A web-based voting management system built with Python Flask and MySQL, designed to manage elections, voter registration, candidate information, secure voting, and election results.

> **Project Note:** This project is based on an existing project. Modifications, setup, and improvements should be documented accurately. Original source: [Add original author/repository attribution here].

## Overview

VoteHub provides a centralized platform for conducting and managing online elections. It includes separate interfaces for administrators, voters, and candidates, with features for election management, voter verification, vote recording, and result reporting.

## Features

- **User Authentication** – Registration, login, and account management.
- **OTP Verification** – Email-based OTP verification.
- **Voter Management** – Manage registered voters and their profiles.
- **Election Management** – Create and manage elections.
- **Candidate Management** – Add candidates and manage candidate profiles.
- **Online Voting** – Allow eligible voters to participate in elections.
- **Face Verification** – Face verification functionality.
- **QR Code Integration** – QR code generation functionality.
- **Election Results** – View and publish election results.
- **Admin Dashboard** – Centralized election administration.
- **Analytics and Reports** – Election statistics and reports.
- **Audit Logs** – Maintain records of important system activities.

## Technology Stack

| Category | Technology |
|---|---|
| Backend | Python, Flask |
| Frontend | HTML5, CSS3, JavaScript |
| Database | MySQL |
| Database Management | MySQL / XAMPP |
| Email Service | Gmail SMTP |
| Authentication | Session / JWT-based services |
| Version Control | Git and GitHub |

## Project Structure

```text
VoteHub/
│
├── app/
│   ├── models/
│   ├── routes/
│   ├── services/
│   ├── static/
│   │   ├── css/
│   │   ├── js/
│   │   └── images/
│   ├── templates/
│   ├── utils/
│   └── __init__.py
│
├── database/
│   ├── schema.sql
│   ├── seed.sql
│   └── voting_system.sql
│
├── docs/
├── tests/
├── config.py
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Prerequisites

Install the following:

- Python 3.14 or another compatible Python version.
- XAMPP.
- MySQL.
- Git.

### 2. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/VoteHub.git
cd VoteHub
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the Database

1. Start Apache and MySQL through XAMPP.
2. Open phpMyAdmin.
3. Create a database named `votehub_db`.
4. Import the appropriate SQL schema from the `database/` directory.
5. Follow the database documentation if additional setup or seed data is required.

### 6. Configure Environment Variables

Create a `.env` file in the project root.

Example:

```env
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=
MYSQL_DB=votehub_db

MAIL_USERNAME=your_email@gmail.com
MAIL_APP_PASSWORD=your_gmail_app_password
```

Configure any additional variables required by `config.py`.

**Security:** Never upload your `.env` file, database credentials, Gmail App Passwords, or secret keys to GitHub.

### 7. Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

## Screenshots

Screenshots of the application can be added here.

```text
screenshots/
├── homepage.png
├── login.png
├── admin-dashboard.png
├── voter-dashboard.png
└── election-results.png
```

## Testing

Run the project tests using:

```bash
pytest
```

## Security Considerations

- Keep application credentials in environment variables.
- Never commit passwords or API keys.
- Restrict administrative access.
- Validate user input.
- Protect voter information.
- Review authentication and authorization controls before deployment.

**Note:** This project should not be considered suitable for real-world public elections without independent security audits and appropriate verification.

## Future Improvements

- Improved election security.
- Enhanced dashboard analytics.
- Better mobile responsiveness.
- Additional verification mechanisms.
- Deployment to a production hosting platform.


## License

Refer to the original project's license before redistributing or modifying this project. Do not add a new license unless you have the rights to do so.

---

**VoteHub – Online Voting Management System**

Built with Python Flask and MySQL.
