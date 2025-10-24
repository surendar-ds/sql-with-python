import mysql.connector

try:
    conn = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password="2005",
        database="sql_with_python"
    )

    if conn.is_connected():
        print("✅ Successfully connected to the database")
    else:
        print("❌ Connection failed")

except mysql.connector.Error as err:
    print(f"⚠️ Error: {err}")

finally:
    if 'conn' in locals() and conn.is_connected():
        conn.close()
        print("🔒 Connection closed")

print("🏁 Script finished running.")
