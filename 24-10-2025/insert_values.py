import pymysql

try:
    # ---------- Connect to MySQL ----------
    connection = pymysql.connect(
        host="localhost",
        port=3306,
        user="root",
        password="2005",
        database="sql_with_python"
    )

    print("✅ Connected to MySQL successfully!")

    # Create a cursor object
    cursor = connection.cursor()

    # ---------- INSERT DATA ----------
    insert_query = """
    INSERT INTO students (name, age, course)
    VALUES (%s, %s, %s)
    """
    student_data = [
        ("Priya", 21, "Computer Science"),
        ("Surendar", 22, "Data Analytics"),
        ("Kavin", 20, "AI and ML"),
    ]

    cursor.executemany(insert_query, student_data)
    connection.commit()
    print("🧾 Records inserted successfully!")

    # ---------- FETCH DATA ----------
    select_query = "SELECT * FROM students"
    cursor.execute(select_query)
    rows = cursor.fetchall()

    print("\n📋 Student Records:")
    for row in rows:
        print(f"ID: {row[0]}, Name: {row[1]}, Age: {row[2]}, Course: {row[3]}")

except pymysql.MySQLError as e:
    print(f"❌ MySQL Error: {e}")

finally:
    if 'connection' in locals() and connection.open:
        connection.close()
        print("\n🔒 MySQL connection closed.")
