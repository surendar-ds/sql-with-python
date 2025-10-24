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

    cursor = connection.cursor()

    # ---------- UPDATE RECORD ----------
    update_query = """
    UPDATE students
    set name = %s,
    course = %s, age = %s
    WHERE name = %s
    """
    update_data = ("Zara","Cloud Computing", 20,"Priya")

    cursor.execute(update_query, update_data)
    connection.commit()
    print("🔄 Record updated successfully!")

    # ---------- FETCH UPDATED DATA ----------
    print("\n📋 Updated Student Records:")
    cursor.execute("SELECT * FROM students")
    for row in cursor.fetchall():
        print(f"ID: {row[0]}, Name: {row[1]}, Age: {row[2]}, Course: {row[3]}")

    # ---------- DELETE RECORD ----------
    delete_query = "DELETE FROM students WHERE name = %s"
    delete_data = ("Kavin",)

    cursor.execute(delete_query, delete_data)
    connection.commit()
    print("\n🗑️ Record deleted successfully!")

    # ---------- FETCH AFTER DELETE ----------
    print("\n📋 Remaining Student Records:")
    cursor.execute("SELECT * FROM students")
    for row in cursor.fetchall():
        print(f"ID: {row[0]}, Name: {row[1]}, Age: {row[2]}, Course: {row[3]}")

except pymysql.MySQLError as e:
    print(f"❌ MySQL Error: {e}")

finally:
    if 'connection' in locals() and connection.open:
        connection.close()
        print("\n🔒 MySQL connection closed.")
