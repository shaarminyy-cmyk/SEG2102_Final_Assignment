
import time
import hashlib
import hmac
import getpass
import mysql.connector
from mysql.connector.pooling import MySQLConnectionPool
from flask import Flask, request, jsonify

app = Flask(__name__)

# Connect to MySQL
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": None,
    "database": "sql_injection_experiment"
}

connection_pool = None

def get_connection():
    return connection_pool.get_connection()


def verify_password(password, stored_hash):
    try:
        salt_hex, expected_hash = stored_hash.split("$")
        salt = bytes.fromhex(salt_hex)

        calculated_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode(),
            salt,
            600000
        ).hex()

        return hmac.compare_digest(calculated_hash, expected_hash)

    except Exception:
        return False


@app.route("/login", methods=["POST"])
def login():
    start = time.perf_counter()

    data = request.get_json(silent=True) or {}
    mode = data.get("mode", "protected")
    username = data.get("username", "")
    password = data.get("password", "")

    conn = get_connection()
    cursor = conn.cursor()

    if mode == "vulnerable":
        query = (
            "SELECT user_id, username, password_hash, role, status "
            "FROM users WHERE username = '" + str(username) +
            "' AND status = 'Active'"
        )
        cursor.execute(query)

    else:
        query = (
            "SELECT user_id, username, password_hash, role, status "
            "FROM users WHERE username = %s AND status = 'Active'"
        )
        cursor.execute(query, (username,))

    user = cursor.fetchone()

    authenticated = bool(
        user and verify_password(password, user[2])
    )

    cursor.close()
    conn.close()

    elapsed = round((time.perf_counter() - start) * 1000, 2)

    return jsonify({
        "mode": mode,
        "status": "success" if authenticated else "failed",
        "response_time_ms": elapsed
    })


if __name__ == "__main__":
    DB_CONFIG["password"] = getpass.getpass("MySQL root password: ")

    # Create MySQL connection pool
    connection_pool = MySQLConnectionPool(
        pool_name="mysql_pool",
        pool_size=5,
        **DB_CONFIG
    )

    print("MySQL connection pool created successfully!")

    app.run(host="127.0.0.1", port=5001, debug=False)
