
import mysql.connector
import hashlib
import secrets
import getpass

# Set the shared test password
new_password = getpass.getpass("Enter shared test password: ")

# Generate salt using Nicole's method
salt = secrets.token_bytes(16)

# Generate password hash
password_hash = hashlib.pbkdf2_hmac(
    "sha256",
    new_password.encode(),
    salt,
    600000
)

# Combine salt and hash
stored_hash = salt.hex() + "$" + password_hash.hex()

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password=getpass.getpass("MySQL root password: "),
    database="sql_injection_experiment"
)

cursor = conn.cursor()

# Update only user1
cursor.execute("""
    UPDATE users
    SET password_hash = %s
    WHERE username = %s
""", (stored_hash, "user1"))

if cursor.rowcount == 1:
    conn.commit()
    print("user1 password updated successfully!")
else:
    conn.rollback()
    print("Update failed. Check whether user1 exists.")

cursor.close()
conn.close()
