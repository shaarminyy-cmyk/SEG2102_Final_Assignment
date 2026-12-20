from time import perf_counter
import mysql.connector
import hashlib
import getpass

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password=getpass.getpass("MySQL root password: "),
    database="sql_injection_experiment"
)

cursor = conn.cursor()

# Retrieve the test account's stored salt and hash
cursor.execute("""
    SELECT password_hash
    FROM users
    WHERE username = %s
""", ("user1",))

stored_hash = cursor.fetchone()[0]

salt_hex, original_hash_hex = stored_hash.split("$")
salt = bytes.fromhex(salt_hex)

# Function to generate candidate hash
def generate_hash(password):
    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt,
        600000
    )
    return salt.hex() + "$" + password_hash.hex()


# Test inputs
correct_password = getpass.getpass("Enter correct test password: ")

test_cases = [
    ("Successful Login", "user1", correct_password),
    ("Incorrect Password", "user1", "WrongLogin2026!"),
    ("Login Manipulation", "' OR '1'='1' -- ", "WrongLogin2026!")
]

for run in range(1, 6):
    print(f"\n========== RUN {run} ==========")

    for test_name, username, password in test_cases:

        candidate_hash = generate_hash(password)

        print("\nTest:", test_name)

        # Vulnerable query: direct string concatenation
        vulnerable_query = (
            "SELECT username, role, status "
            "FROM users "
            "WHERE username = '" + username +
            "' AND password_hash = '" + candidate_hash +
            "' AND status = 'Active'"
        )

        start = perf_counter()

        cursor.execute(vulnerable_query)
        vulnerable_result = cursor.fetchall()

        vulnerable_time = (perf_counter() - start) * 1000

        print("Vulnerable Result:", vulnerable_result)
        print("Vulnerable Response Time:",
              round(vulnerable_time, 4), "ms")

        # Protected query: parameterized query
        protected_query = """
        SELECT username, role, status
        FROM users
        WHERE username = %s
        AND password_hash = %s
        AND status = 'Active'
        """

        start = perf_counter()

        cursor.execute(
            protected_query,
            (username, candidate_hash)
        )

        protected_result = cursor.fetchall()

        protected_time = (perf_counter() - start) * 1000

        print("Protected Result:", protected_result)
        print("Protected Response Time:",
              round(protected_time, 4), "ms")

cursor.close()
conn.close()
