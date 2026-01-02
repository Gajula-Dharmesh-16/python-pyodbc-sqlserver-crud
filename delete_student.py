import pyodbc
connection = pyodbc.connect(
    "DRIVER={SQL Server};"
    "SERVER=localhost;"
    "DATABASE=StudentDB;"
    "Trusted_Connection=yes;",
    autocommit=True
)

cursor = connection.cursor()
cursor.execute("DELETE FROM Students WHERE std_id = 9;")
cursor.close()
connection.close()
print("✅ Data deleted successfully")