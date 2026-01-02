import pyodbc

connection = pyodbc.connect(
    "DRIVER={SQL Server};"
    "SERVER=localhost;"
    "DATABASE=StudentDB;"
    "Trusted_Connection=yes;",
    autocommit=True
)

cursor = connection.cursor()

cursor.execute("Select count(*) from Students")

rows = cursor.fetchall()
for row in rows:
    print(row)
cursor.close()
connection.close()
