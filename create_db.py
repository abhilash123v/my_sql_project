import mysql.connector

mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  password="Abhilash3#"
)
mycursor = mydb.cursor()

mycursor.execute("CREATE DATABASE IF NOT EXISTS company_db_2")
print("Database created successfully")

mycursor.execute("USE company_db_2")
print("Using database company_db_2")

mycursor.execute("CREATE TABLE IF NOT EXISTS employees (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(255), salary INT)")
print("Table 'employees' created successfully")

mydb.close()


