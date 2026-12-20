import mysql.connector

# Connect to MySQL database
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Koweitian2005454",
    database="sql_injection_experiment"
)

if conn.is_connected():
    print("Successfully connected to MySQL!")

    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM users")

    total_users = cursor.fetchone()[0]
    print("Total users:", total_users)

    cursor.close()
    conn.close()
