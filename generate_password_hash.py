"""
Password Hash Generator for League Blocker
Run this script to generate a password hash for OVERRIDE_PASSWORD
"""
import sys
from utils import hash_password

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

