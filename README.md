# 🎫 IT Helpdesk Support Portal

A modern, web-based **IT Helpdesk Support Portal** built using **Python, Flask, SQLite, HTML5, CSS3, and JavaScript**.

This project provides a centralized platform for managing IT support requests, tracking ticket status, managing employee information, viewing dashboard analytics, and maintaining IT assets.

It includes separate access for administrators and employees, employee profile management, ticket tracking, and asset management.

## ✨ Features

- 🔐 Secure user login and authentication
- 📝 Employee registration
- 👨‍💼 Separate Admin and Employee roles
- 📊 Interactive Admin Dashboard
- 🎫 Create and raise support tickets
- 📋 View and manage support tickets
- 🔄 Update ticket status
- 👥 Employee information and profile management
- 🖥️ IT Asset Management
- 📦 Track asset details and assignments
- 💬 Flash messages and user feedback
- 📱 Responsive user interface
- 🎨 Modern dashboard design
- 🗄️ SQLite database integration
- 🔒 Password hashing for secure authentication

## 🛠️ Technologies

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| SQLite | Database management |
| HTML5 | Webpage structure |
| CSS3 | Styling and layout |
| JavaScript | Frontend interactions |
| Werkzeug | Password hashing and security |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
IT-Helpdesk-Support-Portal/
│
├── app.py
├── requirements.txt
├── .gitignore
├── README.md
├── LICENSE
│
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── tickets.html
│   ├── ticket_form.html
│   └── assets.html
│
├── static/
│   ├── style.css
│   └── script.js
│
└── screenshots/
    ├── 01-login.png
    ├── 02-admin-dashboard.png
    ├── 03-support-tickets.png
    ├── 04-raise-ticket.png
    ├── 05-asset-management.png
    ├── 06-employee-profile.png
    ├── 07-ticket-status-dropdown.png
    └── 08-ticket-status-open.png
```

## 🔑 User Roles

### 👨‍💼 Administrator

- Access the Admin Dashboard
- View support tickets
- Manage ticket status
- View employee information
- Access employee profiles
- Manage IT assets
- Monitor helpdesk activities

### 👤 Employee

- Register and log in
- Access personal dashboard
- Create support tickets
- View submitted tickets
- Track ticket status
- View personal profile information

## 🎫 Ticket Management

Employees can raise IT support requests by providing relevant information.

Ticket records include:

- Ticket title
- Description
- Category
- Priority
- Current status
- Employee information
- Creation date

Administrators can view submitted tickets and update their status.

## 🖥️ IT Asset Management

The portal includes an asset management section to maintain IT equipment information.

Asset records include:

- Asset name
- Asset type
- Serial number
- Assigned employee
- Asset status
- Creation date

## 🔐 Authentication and Security

The application includes:

- User authentication
- Session-based login management
- Role-based access control
- Password hashing using Werkzeug
- SQLite database integration
- Protected application routes

## 📸 Project Screenshots

### 1. Login Page

![Login Page](screenshots/01-login.png)

### 2. Admin Dashboard

![Admin Dashboard](screenshots/02-admin-dashboard.png)

### 3. Support Tickets

![Support Tickets](screenshots/03-support-tickets.png)

### 4. Raise a Support Ticket

![Raise Ticket](screenshots/04-raise-ticket.png)

### 5. Asset Management

![Asset Management](screenshots/05-asset-management.png)

### 6. Employee Profile

![Employee Profile](screenshots/06-employee-profile.png)

### 7. Ticket Status Dropdown

![Ticket Status Dropdown](screenshots/07-ticket-status-dropdown.png)

### 8. Ticket Status

![Ticket Status](screenshots/08-ticket-status-open.png)

## 🚀 How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/aakashnath/IT-Helpdesk-Support-Portal.git
```

### 2. Open the Project Folder

```bash
cd IT-Helpdesk-Support-Portal
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python app.py
```

### 7. Open in Browser

Visit:

```text
http://127.0.0.1:5000
```

## 🗄️ Database

The application uses **SQLite** for storing:

- User information
- Support tickets
- IT asset records
- Application settings

The database is initialized automatically by the application when required.

## 🎯 Project Objective

The objective of this project is to develop a practical IT Helpdesk Support Portal that simplifies support request management and IT asset tracking.

It demonstrates backend development, database operations, user authentication, role-based access, CRUD operations, and frontend integration.

## 📚 Learning Outcomes

- Python backend development
- Flask application development
- SQLite database operations
- SQL queries and database relationships
- User authentication and authorization
- Password hashing
- CRUD operations
- Session management
- HTML and CSS frontend development
- JavaScript DOM manipulation
- Git and GitHub version control
- Project structure and documentation

## 🔮 Future Improvements

- 📧 Email notifications for ticket updates
- 🔔 Real-time notifications
- 📈 Advanced dashboard analytics
- 📊 Ticket resolution reports
- 🔍 Advanced search and filtering
- 📎 File attachments for support tickets
- ⏱️ Ticket response and resolution tracking

## 📄 License

This project is licensed under the MIT License.

## 👨‍💻 Author

**Aakash Nath**

**B.Tech in Information Technology**  
Government College of Engineering and Leather Technology, Kolkata

**GitHub:** [github.com/aakashnath](https://github.com/aakashnath)

## ⭐ Support

If you find this project useful, consider giving it a ⭐ on GitHub.

---

**Built with ❤️ using Python, Flask, SQLite, HTML, CSS & JavaScript.**
