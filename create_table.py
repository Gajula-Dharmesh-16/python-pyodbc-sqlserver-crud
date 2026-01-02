import pyodbc
connection = pyodbc.connect(
    "DRIVER={SQL Server};"
    "SERVER=localhost;"
    "DATABASE=StudentDB;"
    "Trusted_Connection=yes;",
    autocommit=True
)

cursor = connection.cursor()
cursor.execute("create table Students (Std_id int primary key identity(1,1),std_name varchar(50),"
               "std_age int,std_city varchar(50),std_phone varchar(10),std_email varchar(50),std_Marks int)")
connection.commit()
connection.close()

print("Table Was Created Sucessfully")