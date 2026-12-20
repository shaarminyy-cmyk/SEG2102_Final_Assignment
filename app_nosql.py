import os
import json
import time
import hmac
import hashlib
from flask import Flask, request, jsonify, render_template_string
from pymongo import MongoClient

app = Flask(__name__)

# Uses MONGO_URI environment variable if set; falls back to your local experiment URI
MONGO_URI = os.environ.get(
    "MONGO_URI",
    "mongodb+srv://24085888_db_user:shaa@cluster0.zjy82eo.mongodb.net/"
)
client = MongoClient(MONGO_URI)
db = client["security_experiment"]
users_col = db["users"]

HTML_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>NoSQL Login Experiment</title>
    <style>
        body { font-family: Arial, sans-serif; background: #ffffff; color: #111; max-width: 720px; margin: 40px auto; padding: 0 20px; }
        h1 { font-size: 24px; margin-bottom: 20px; }
        .card { border: 1px solid #ddd; border-radius: 8px; padding: 20px; background: #fff; }
        label { display: block; font-weight: bold; margin-top: 14px; margin-bottom: 6px; font-size: 14px; }
        select, input { width: 100%; padding: 10px; border: 1px solid #888; border-radius: 4px; box-sizing: border-box; font-size: 14px; }
        button { margin-top: 18px; padding: 10px 18px; background: #0f764a; color: #fff; border: none; border-radius: 5px; font-size: 14px; cursor: pointer; }
        button:hover { background: #0c5e3b; }
        h2 { font-size: 18px; margin-top: 28px; margin-bottom: 10px; }
        pre { background: #f2f2f2; padding: 16px; border-radius: 6px; font-size: 13px; overflow-x: auto; }
    </style>
</head>
<body>
    <h1>NoSQL Authentication Security Experiment</h1>
    <div class="card">
        <label for="mode">Security Mode</label>
        <select id="mode">
            <option value="vulnerable">Vulnerable (Unvalidated Query / Operator Injection Allowed)</option>
            <option value="protected">Protected (Strict Type Check &amp; Operator Rejection)</option>
        </select>

        <label for="username">Username (String or JSON object, e.g. {"$ne": null})</label>
        <input type="text" id="username" placeholder='user1 or {"$ne": null}'>

        <label for="password">Password (String or JSON object, e.g. {"$ne": null})</label>
        <input type="text" id="password" placeholder='TestLogin2026! or {"$ne": null}'>

        <button onclick="submitTest()">Submit Login Test</button>
    </div>

    <h2>Test Output &amp; Latency</h2>
    <pre id="output">Click "Submit Login Test" to run a trial.</pre>

    <script>
        function parseMaybeJson(val) {
            const trimmed = val.trim();
            if ((trimmed.startsWith("{") && trimmed.endsWith("}")) ||
                (trimmed.startsWith("[") && trimmed.endsWith("]")) ||
                trimmed === "true" || trimmed === "false" || trimmed === "null" ||
                (trimmed !== "" && !isNaN(trimmed))) {
                try {
                    return JSON.parse(trimmed);
                } catch (e) {
                    return val;
                }
            }
            return val;
        }

        async function submitTest() {
            const mode = document.getElementById("mode").value;
            const rawUser = document.getElementById("username").value;
            const rawPass = document.getElementById("password").value;

            const payload = {
                mode: mode,
                username: parseMaybeJson(rawUser),
                password: parseMaybeJson(rawPass)
            };

            const res = await fetch("/login", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(payload)
            });

            const data = await res.json();
            document.getElementById("output").textContent = JSON.stringify(data, null, 2);
        }
    </script>
</body>
</html>
"""


def verify_password(stored_hash: str, plain_password: str) -> bool:
    try:
        if "$" not in stored_hash:
            return False
        salt_hex, expected_digest = stored_hash.split("$", 1)
        salt = bytes.fromhex(salt_hex)
        computed_digest = hashlib.pbkdf2_hmac(
            "sha256",
            plain_password.encode("utf-8"),
            salt,
            600000
        )
        return hmac.compare_digest(computed_digest.hex(), expected_digest)
    except (ValueError, TypeError):
        return False


@app.route("/", methods=["GET"])
def index():
    return render_template_string(HTML_PAGE)


@app.route("/login", methods=["POST"])
def login():
    start_time = time.perf_counter()
    data = request.get_json(silent=True) or {}
    mode = data.get("mode", "vulnerable")
    username = data.get("username", "")
    password = data.get("password", "")

    if mode == "protected":
        if not isinstance(username, str) or not isinstance(password, str):
            elapsed_ms = round((time.perf_counter() - start_time) * 1000, 2)
            return jsonify({
                "mode": "protected",
                "status": "blocked",
                "reason": "Invalid input type: expected string primitives only",
                "response_time_ms": elapsed_ms
            }), 400

        if "$" in username or "." in username or "$" in password:
            elapsed_ms = round((time.perf_counter() - start_time) * 1000, 2)
            return jsonify({
                "mode": "protected",
                "status": "blocked",
                "reason": "Disallowed operator character in input",
                "response_time_ms": elapsed_ms
            }), 400

        if not username or not password:
            elapsed_ms = round((time.perf_counter() - start_time) * 1000, 2)
            return jsonify({
                "mode": "protected",
                "status": "failed",
                "reason": "Empty credentials",
                "response_time_ms": elapsed_ms
            }), 401

        query = {"username": username}
        user = users_col.find_one(query, {"_id": 0})
        elapsed_ms = round((time.perf_counter() - start_time) * 1000, 2)

        if user and verify_password(user.get("password_hash", ""), password):
            return jsonify({
                "mode": "protected",
                "status": "success",
                "authenticated_user": user.get("username"),
                "role": user.get("role"),
                "query_executed": str(query),
                "response_time_ms": elapsed_ms
            }), 200

        return jsonify({
            "mode": "protected",
            "status": "failed",
            "query_executed": str(query),
            "response_time_ms": elapsed_ms
        }), 401

    # Vulnerable mode: allows raw dict/operator injection into MongoDB filter
    query = {"username": username}
    if isinstance(password, dict):
        query["password_hash"] = password
        user = users_col.find_one(query, {"_id": 0})
        elapsed_ms = round((time.perf_counter() - start_time) * 1000, 2)

        if user:
            return jsonify({
                "mode": "vulnerable",
                "status": "success",
                "authenticated_user": user.get("username"),
                "role": user.get("role"),
                "query_executed": str(query),
                "response_time_ms": elapsed_ms
            }), 200

        return jsonify({
            "mode": "vulnerable",
            "status": "failed",
            "query_executed": str(query),
            "response_time_ms": elapsed_ms
        }), 401

    user = users_col.find_one(query, {"_id": 0})
    elapsed_ms = round((time.perf_counter() - start_time) * 1000, 2)

    if user and isinstance(password, str) and verify_password(user.get("password_hash", ""), password):
        return jsonify({
            "mode": "vulnerable",
            "status": "success",
            "authenticated_user": user.get("username"),
            "role": user.get("role"),
            "query_executed": str(query),
            "response_time_ms": elapsed_ms
        }), 200

    return jsonify({
        "mode": "vulnerable",
        "status": "failed",
        "query_executed": str(query),
        "response_time_ms": elapsed_ms
    }), 401


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)