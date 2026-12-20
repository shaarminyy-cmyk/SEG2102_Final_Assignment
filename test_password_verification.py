
import mysql.connector
import hashlib
import hmac
import getpass

def verify_password(password, stored_hash):
    salt_hex, hash_hex = stored_hash.split("$")

    salt = bytes.fromhex(salt_hex)
    original_hash = bytes.fromhex(hash_hex)

    new_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt,
        600000
    )

    return hmac.compare_digest(new_hash, original_hash)


# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password=getpass.getpass("MySQL root password: "),
    database="sql_injection_experiment"
)

cursor = conn.cursor()

# Retrieve stored hash
cursor.execute("""
    SELECT password_hash
    FROM users
    WHERE username = %s
""", ("user1",))

result = cursor.fetchone()

if result:
    stored_hash = result[0]

    entered_password = getpass.getpass("Enter test password: ")

    if verify_password(entered_password, stored_hash):
        print("Password verification: SUCCESS")
    else:
        print("Password verification: FAILED")
else:
    print("Test account not found")

cursor.close()
conn.close()
