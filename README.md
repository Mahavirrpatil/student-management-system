# Advanced Student Management System

A feature-rich **Student Management System** built using **Python, CustomTkinter, and MySQL**.  
This application provides an intuitive GUI for managing student records with advanced features like photo upload, search functionality, Excel export, and dashboard analytics.

## Technologies Used

- Python
- CustomTkinter
- Tkinter Treeview
- MySQL
- Pandas
- Matplotlib
- Pillow (PIL)

## Features

✔ Secure Admin Login System  
✔ Add, Update, Delete Student Records  
✔ Student Search Functionality  
✔ Upload and Preview Student Photos  
✔ Export Student Data to Excel  
✔ Dashboard Analytics with Graph Visualization  
✔ Interactive Table Interface using Tkinter Treeview  
✔ Dark Mode User Interface  
✔ Modular and Organized Project Structure  

## Application Dashboard

The dashboard provides easy navigation and allows administrators to manage student records efficiently.

## Project Structure
Student-Management-System
│
├── main.py
├── photos/
├── students.xlsx
├── README.md

## Database Structure

Create a MySQL database named:
student_db

Create table:

CREATE TABLE students (
roll_no VARCHAR(10) PRIMARY KEY,
name VARCHAR(100),
course VARCHAR(100),
phone VARCHAR(15),
email VARCHAR(100),
photo TEXT
);

## Installation
1)Install Required Libraries

pip install customtkinter
pip install mysql-connector-python
pip install pillow
pip install pandas
pip install matplotlib

2)Configure Database
db = mysql.connector.connect(
host="localhost",
user="root",
password="",
database="student_db"
)

3)Run the Application
python main.py

## Screenshots
Add screenshots of the application here:
LoginScreen
Dashboard Interface
Student Table
Analytics Chart

Author
Mahavir Ravindra Patil