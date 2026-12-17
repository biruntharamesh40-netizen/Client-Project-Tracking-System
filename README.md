
# Client Project Tracking System

## 📌 Project Description
The Client Project Tracking System is a web-based application developed to manage client information, employee details, project assignments, and payment records in one centralized platform.

It helps organizations track project progress, maintain client records, manage employee assignments, and monitor payments efficiently.

## 🎯 Objectives
- To maintain client details in a centralized database.
- To manage employee information.
- To create and track client projects.
- To assign employees to different projects.
- To manage and monitor project payments.
- To reduce manual record-keeping and improve data management.

## 🛠️ Technologies Used

**Frontend:**
- HTML
- CSS
- JavaScript

**Backend:**
- Python
- Flask

**Database:**
- MySQL

**Development Tools:**
- Visual Studio Code
- MySQL Workbench
- Git and GitHub

## ✨ Key Features

1. **Client Management** – Store and manage client information.
2. **Employee Management** – Maintain employee details.
3. **Project Management** – Create and manage project records.
4. **Project Assignment** – Assign employees to projects.
5. **Payment Management** – Maintain project payment details.
6. **Dashboard** – Access project-related information through a centralized interface.

## 🗄️ Database Design

The project uses a MySQL relational database named `cpts_db`.

It contains five main tables:

| Table Name | Purpose |

| clients    | Stores client details |
| employees  | Stores employee details |
| projects   | Stores project information |
| project_assignments | Manages employee-project assignments |
| payments   | Stores payment records |

## 📂 Project Structure

```text
Client_Project_Tracking_System/
│
├── app.py
├── db.py
├── schema.sql
├── requirements.txt
├── .env.example
├── .gitignore
│
├── templates/
│   └── index.html
│
└── static/
    ├── css/
    │   └── style.css
    └── js/
        └── script.js
```

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/biruntharamesh40-netizen/Client-Project-Tracking-System.git
```

### Step 2: Open the Project Folder

```bash
cd Client-Project-Tracking-System
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure MySQL Database

- Open MySQL Workbench.
- Execute the SQL commands in `schema.sql`.
- This creates the required database and tables.

### Step 6: Configure Environment Variables

Create a `.env` file in the project root using `.env.example` as a template.

Add your own database credentials:


DB_HOST=127.0.0.1
DB_PORT=3306
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_NAME=cpts_db


### Step 7: Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## 🎓 Project Purpose

This project was developed as an academic DBMS project to understand database connectivity, relational database management, CRUD operations, and full-stack web application development.

## 🚀 Future Enhancements

- User authentication and role-based access.
- Advanced project progress tracking.
- Payment reports and analytics.
- Search and filtering options.
- Data visualization through interactive dashboards.
- Online deployment for remote access.


