
import mysql.connector
import hashlib
import secrets
import getpass

# 1. Test account credentials
username = "test_user1"
password = getpass.getpass("Enter test password: ")

# 2. Generate salt
salt = secrets.token_bytes(16)

# 3. Generate password hash
password_hash = hashlib.pbkdf2_hmac(
    "sha256",
    password.encode(),
    salt,
    600000
)

# 4. Combine salt and hash
hashed_password = salt.hex() + "$" + password_hash.hex()

# 5. Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password=getpass.getpass("Enter MySQL root password: "),
    database="sql_injection_experiment"
)

cursor = conn.cursor()

# 6. Insert test account
cursor.execute("""
    INSERT INTO login_test_users
    (username, email, password_hash, role, status)
    VALUES (%s, %s, %s, %s, %s)
""", (
    username,
    "test_user1@example.test",
    hashed_password,
    "User",
    "Active"
))

conn.commit()

print("Test account created successfully!")

cursor.close()
conn.close()
