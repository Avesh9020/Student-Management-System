# Student Management System

## Project Overview

The Student Management System is a Python-based application integrated with MySQL to manage student records efficiently.

The application allows users to add, view, search, update, and delete student information using CRUD operations.

## Technologies Used

- Python 3.13
- MySQL
- MySQL Connector
- Object-Oriented Programming (OOP)

## Features

- Add new student records
- View all student records
- Search students by ID
- Update student information
- Delete student records
- Store student information in MySQL database

## Project Structure

```text
Student-Management-System/
│
├── Database/
│   └── student_db.sql
│
├── Src/
│   ├── __init__.py
│   ├── database.py
│   ├── student.py
│   ├── main.py
│   └── test_connection.py
│
├── README.md
├── requirements.txt
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd Student-Management-System
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Setup MySQL Database

- Open MySQL Workbench.
- Execute the SQL script from `Database/student_db.sql`.
- Update MySQL credentials in `Src/database.py`.

### 5. Run the application

```bash
python .\Src\main.py
```

## CRUD Operations

| Operation | Description |
|---|---|
| Create | Add student records |
| Read | View and search records |
| Update | Modify student information |
| Delete | Remove student records |

## Learning Outcomes

- Python programming and OOP concepts.
- MySQL database connectivity.
- CRUD operations implementation.
- SQL queries and database management.
- Modular application development.

## Author

Developed as a Python and MySQL project.

## Project Screenshots

### 1. Main Menu
![Main Menu](images/main_menu.png)

### 2. Student Records
![Student Records](images/student_records.png)

### 3. MySQL Database
![MySQL Students Table](images/mysql_students_table.png)
