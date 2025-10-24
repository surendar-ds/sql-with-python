import pymysql
conn=pymysql.connect(
    host="localhost",
    port=3306,
    user="root",
    password="2005",
    database="sql_with_python"
)
if conn:
    print("Successfully connected to the database")
else:
    print("Connection failed")
    