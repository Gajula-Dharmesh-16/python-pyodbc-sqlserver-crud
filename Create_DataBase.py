# Open The terminal do pip install pyodbc to install pyodbc package
import pyodbc


connection = pyodbc.connect(
    "DRIVER={SQL Server};"
    "SERVER=localhost;"
    "Trusted_Connection=yes;",
    autocommit=True
)

cursor = connection.cursor()
cursor.execute("IF DB_ID('StudentDB') IS NULL CREATE DATABASE StudentDB")
connection.commit()
connection.close()

print("✅ Database Created")
 