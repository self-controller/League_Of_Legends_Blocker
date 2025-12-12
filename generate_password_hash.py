"""
Password Hash Generator for League Blocker
Run this script to generate a password hash for OVERRIDE_PASSWORD
"""
import hashlib
import os
import sys

# Path setup (same as main script)
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SALT_FILE = os.path.join(SCRIPT_DIR, ".salt")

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

if __name__ == "__main__":
    print("=" * 60)
    print("  LEAGUE BLOCKER - PASSWORD HASH GENERATOR")
    print("=" * 60)
    print()
    
    # Get password from user
    password = input("Enter your desired emergency password: ").strip()
    
    if not password:
        print("Error: Password cannot be empty!")
        sys.exit(1)
    
    # Generate hash
    password_hash = hash_password(password)
    
    print()
    print("=" * 60)
    print("  COPY THIS LINE TO YOUR lol_blocker.pyw FILE:")
    print("=" * 60)
    print()
    print(f"OVERRIDE_PASSWORD = '{password_hash}'")
    print()
    print("=" * 60)
    print()
    print("Instructions:")
    print("1. Copy the line above")
    print("2. Open lol_blocker.pyw")
    print("3. Find the line: OVERRIDE_PASSWORD = '...'")
    print("4. Replace it with the line above")
    print("5. Save the file")
    print()
    print("Your password is now set!")
    print()

