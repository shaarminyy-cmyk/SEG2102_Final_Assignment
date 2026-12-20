
import mysql.connector
from getpass import getpass

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password=getpass("Enter MySQL password: "),
    database="sql_injection_experiment"
)

cursor = conn.cursor()

# Check total users
cursor.execute("SELECT COUNT(*) FROM users")
print("Total users:", cursor.fetchone()[0])

# Check user roles
cursor.execute("SELECT DISTINCT role FROM users")
print("User roles:", cursor.fetchall())

# Check user status
cursor.execute("SELECT DISTINCT status FROM users")
print("User statuses:", cursor.fetchall())

cursor.close()
conn.close()
