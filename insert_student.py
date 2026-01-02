import pyodbc

connection = pyodbc.connect(
    "DRIVER={SQL Server};"
    "SERVER=localhost;"
    "DATABASE=StudentDB;"
    "Trusted_Connection=yes;",
    autocommit=True
)

cursor = connection.cursor()

cursor.execute("""
INSERT INTO Students
(std_name, std_age, std_city, std_phone, std_email, std_Marks)
VALUES
('Dharmesh',24,'Bhojanam','8341955095','gajuladharmesh@gmail.com',89),
('Manikanth',22,'Hyderabad','9876543210','manikanth@gmail.com',78),
('Sreedhar',20,'Vijayawada','9123456780','sreedhar@gmail.com',85),
('Sreekanth',23,'Chennai','9988776655','sreekanth@gmail.com',80),
('Lakshman',21,'Bangalore','8877665544','lakshman@gmail.com',75),
('Hari',25,'Mumbai','7766554433','hari@gmail.com',82),
('Preethi',22,'Pune','6655443322','preethi@gmail.com',88)
""")

print("✅ Data inserted successfully")

cursor.close()
connection.close()
