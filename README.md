# Python and SQL Server CRUD Application

A menu-driven Python application that connects to Microsoft SQL Server using PYODBC and performs full CRUD operations on student records.

## Features

- Insert a new student
- View all students
- Update an existing student
- Delete a student
- Simple console menu to choose each action

## Tech Stack

- Python
- PYODBC
- Microsoft SQL Server (SSMS)

## Project Structure

- `Create_DataBase.py`: creates the database
- `create_table.py`: creates the students table
- `insert_student.py`, `view_students.py`, `update_student.py`, `delete_student.py`: one script for each CRUD operation
- `main.py`: console menu that runs the operations
- `show_sql_db.sql`: SQL query to view the database

## How to Run

1. Install the requirements and SQL Server with the ODBC driver.
2. Run `Create_DataBase.py` and then `create_table.py` once.
3. Start the application:

```bash
python main.py
```

## Author

Dharmesh Gajula
