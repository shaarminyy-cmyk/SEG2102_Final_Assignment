
import mysql.connector
from getpass import getpass
from time import perf_counter


# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password=getpass("MySQL root password: "),
    database="sql_injection_experiment"
)

cursor = conn.cursor()

# User input for testing
user_input = input("Enter username or SQL injection payload: ")


# 1. Vulnerable Query
print("\n--- Vulnerable Version ---")

vulnerable_query = (
    "SELECT user_id, username, role, status "
    "FROM users WHERE username = '"
    + user_input
    + "' AND status = 'Active'"
)

for run in range (1,6):
    print(f"\nRun {run}")
    
    start = perf_counter()

    cursor.execute(vulnerable_query)
    vulnerable_results = cursor.fetchall()

    vulnerable_time = (perf_counter() - start) * 1000

    print("Number of records returned:", len(vulnerable_results))
    print("Results:", vulnerable_results)
    print("Response time:", round(vulnerable_time, 4), "ms")


# 2. Protected Query
print("\n--- Protected Version ---")

protected_query = """
SELECT user_id, username, role, status
FROM users
WHERE username = %s AND status = 'Active'
"""

for run in range (1,6):
    print(f"\nRun {run}")

    start = perf_counter()

    cursor.execute(protected_query, (user_input,))
    protected_results = cursor.fetchall()

    protected_time = (perf_counter() - start) * 1000

    print("Number of records returned:", len(protected_results))
    print("Results:", protected_results)
    print("Response time:", round(protected_time, 4), "ms")


# Close connection
cursor.close()
conn.close()
