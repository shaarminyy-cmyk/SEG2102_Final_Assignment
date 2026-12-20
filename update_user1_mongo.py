import hashlib
import secrets
import getpass
from pymongo import MongoClient

# 1. Enter the shared test password (TestLogin2026!)
new_password = getpass.getpass("Enter shared test password: ")

# 2. Generate salt and PBKDF2-HMAC-SHA256 hash in Nicole's format (salt_hex$hash_hex)
salt = secrets.token_bytes(16)
password_hash = hashlib.pbkdf2_hmac(
    "sha256",
    new_password.encode("utf-8"),
    salt,
    600000
)
stored_hash = salt.hex() + "$" + password_hash.hex()

# 3. Connect to MongoDB Atlas
MONGO_URI = "mongodb+srv://24085888_db_user:shaa@cluster0.zjy82eo.mongodb.net/"
client = MongoClient(MONGO_URI)
users = client["security_experiment"]["users"]

# 4. Update only user1
result = users.update_one(
    {"username": "user1"},
    {"$set": {"password_hash": stored_hash}}
)

if result.matched_count == 1:
    print("MongoDB user1 password_hash updated successfully!")
else:
    print("Update failed. Check whether user1 exists.")

client.close()