"""
Shared utility functions for League Blocker
"""
import os
import hashlib
import datetime

# Path setup
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SALT_FILE = os.path.join(SCRIPT_DIR, ".salt")
DATA_FILE = os.path.join(SCRIPT_DIR, "lol_tracker.txt")

def get_or_create_salt():
    """Gets the salt from file, or creates a new one if it doesn't exist."""
    if os.path.exists(SALT_FILE):
        try:
            with open(SALT_FILE, "rb") as f:
                salt = f.read()
                # Validate salt size (should be 16 bytes)
                if len(salt) == 16:
                    return salt
                # If salt is wrong size, create a new one
                print(f"Warning: Salt file exists but has wrong size ({len(salt)} bytes, expected 16). Creating new salt.")
        except Exception as e:
            # Log error but continue to create new salt
            pass
    
    # Create new salt
    salt = os.urandom(16)
    try:
        with open(SALT_FILE, "wb") as f:
            f.write(salt)
        print(f"Created new salt file: {SALT_FILE}")
    except Exception as e:
        print(f"Warning: Could not write salt file: {e}")
        pass
    return salt

def hash_password(password):
    """Hashes a password using PBKDF2-HMAC-SHA256."""
    salt = get_or_create_salt()
    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        100_000,
    )
    return password_hash.hex()

def get_today_str():
    """Returns today's date as an ISO format string."""
    return datetime.date.today().isoformat()

def load_data():
    """Loads the current game count from the data file."""
    if not os.path.exists(DATA_FILE):
        return 0
    try:
        with open(DATA_FILE, "r") as f:
            content = f.read().strip().split(",")
            saved_date = content[0]
            saved_count = int(content[1])
            if saved_date == get_today_str():
                return saved_count
            else:
                return 0
    except:
        return 0

