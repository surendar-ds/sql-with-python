import pymysql

try:
    # Connect to MySQL
    connection = pymysql.connect(
        host="localhost",
        port=3306,
        user="root",
        password="2005",
        database="sql_with_python"
    )

    print("✅ Connected to MySQL successfully!")

    # Create a cursor object to execute SQL queries
    cursor = connection.cursor()

    # Create table SQL statement
    create_table_query = """
    CREATE TABLE IF NOT EXISTS students (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(50) NOT NULL,
        age INT,
        course VARCHAR(100)
    )
    """

    # Execute query
    cursor.execute(create_table_query)
    print("🧱 Table 'students' created successfully!")

    # Commit changes
    connection.commit()

except pymysql.MySQLError as e:
    print(f"❌ MySQL Error: {e}")

finally:
    if 'connection' in locals() and connection.open:
        connection.close()
        print("🔒 MySQL connection closed.")
