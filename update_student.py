import pyodbc

connection = pyodbc.connect(
    "DRIVER={SQL Server};"
    "SERVER=localhost;"
    "DATABASE=StudentDB;"
    "Trusted_Connection=yes;",
    autocommit=True
)

cursor = connection.cursor()
cursor.execute("Update Students SET std_city = 'Nandyal' WHERE std_name = 'Dharmesh';")
cursor.execute("Update Students SET std_phone = '9000063882' WHERE std_id= 3;")
cursor.close()
connection.close()
print("✅ Data updated successfully")