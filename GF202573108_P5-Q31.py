"""
Shoolini University - B.Tech CSE (AI) 2025
CSU1162 / CSU1162P - Python Application Programming
End-Term Practical Examination | Group P5 | Question Set P5-Q31
Student : Naitik Kumar            Registration ID : GF202573108

Question P5-Q31: Secure User Registration and Login
Concepts: Operators & Strings, Sets, Custom Exceptions, Modules (hashlib), File Handling
"""

import hashlib
import os

# ----------------------------------------------------------------------------
# Constants (data used exactly as given in the question)
# ----------------------------------------------------------------------------
USERS_FILE = "users.txt"
MIN_LENGTH = 8
SPECIAL_CHARS = {'!', '@', '#', '$', '%', '^', '&', '*'}
COMMON_PASSWORDS = {"password", "12345678", "qwerty123", "admin@123", "welcome1"}


# ----------------------------------------------------------------------------
# Custom exceptions
# ----------------------------------------------------------------------------
class WeakPasswordError(Exception):
    """Raised when a password breaks one or more rules; carries all failed rules."""

    def __init__(self, failed_rules):
        self.failed_rules = failed_rules
        super().__init__("Weak password. Failed rules: " + "; ".join(failed_rules))


class UserExistsError(Exception):
    """Raised when a username is already registered."""


class AuthenticationError(Exception):
    """Raised when login fails (unknown user or wrong password)."""


# ----------------------------------------------------------------------------
# Helper functions
# ----------------------------------------------------------------------------
def hash_password(password):
    """Return the SHA-256 hex digest of the password (never store plain text)."""
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def load_users():
    """Read users.txt and return a dict {username: sha256_hash}."""
    users = {}
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    name, stored_hash = line.split(",", 1)
                    users[name] = stored_hash
    return users


# ----------------------------------------------------------------------------
# Part A - Q1: validate_password
# ----------------------------------------------------------------------------
def validate_password(username, password):
    """Check every rule; raise WeakPasswordError listing ALL failed rules."""
    failed = []

    if len(password) < MIN_LENGTH:
        failed.append("Length must be at least 8 characters")
    if not any(ch.isupper() for ch in password):
        failed.append("Must contain at least one uppercase letter")
    if not any(ch.islower() for ch in password):
        failed.append("Must contain at least one lowercase letter")
    if not any(ch.isdigit() for ch in password):
        failed.append("Must contain at least one digit")
    if not (set(password) & SPECIAL_CHARS):          # set intersection
        failed.append("Must contain at least one special character from {!@#$%^&*}")
    if username.lower() in password.lower():          # case-insensitive
        failed.append("Must not contain the username")
    if password in COMMON_PASSWORDS:                  # set membership
        failed.append("Must not be a common password")

    if failed:
        raise WeakPasswordError(failed)
    return True


# ----------------------------------------------------------------------------
# Part A - Q2: register
# ----------------------------------------------------------------------------
def register(username, password):
    """Register a new user; store 'username,sha256_hash' in users.txt."""
    if username in load_users():
        raise UserExistsError(f"Username '{username}' already exists")
    validate_password(username, password)
    with open(USERS_FILE, "a", encoding="utf-8") as f:
        f.write(f"{username},{hash_password(password)}\n")
    return True


# ----------------------------------------------------------------------------
# Part A - Q3: login
# ----------------------------------------------------------------------------
def login(username, password):
    """Hash the input and compare with the hash stored in the file."""
    users = load_users()
    if username not in users:
        raise AuthenticationError(f"User '{username}' not found")
    if hash_password(password) != users[username]:
        raise AuthenticationError("Incorrect password (hash mismatch)")
    return True


# ----------------------------------------------------------------------------
# Part A - Q4: run all registrations and logins, catching every exception
# ----------------------------------------------------------------------------
def main():
    if os.path.exists(USERS_FILE):        # start clean so the run is repeatable
        os.remove(USERS_FILE)

    registrations = [
        ("riya", "Riya@2026"),
        ("karan", "Qwerty123"),
        ("meera", "M3era#Secure"),
        ("ajay", "admin@123"),
        ("meera", "Another#Pass9"),
        ("dev", "Dev$2k"),
        ("sam", "Tr!cky99Pass"),
    ]
    logins = [
        ("meera", "M3era#Secure"),
        ("sam", "tr!cky99pass"),
    ]

    print("=" * 70)
    print("REGISTRATIONS")
    print("=" * 70)
    for user, pwd in registrations:
        try:
            register(user, pwd)
            print(f"register {user:<6} {pwd:<14} -> SUCCESS")
        except WeakPasswordError as e:
            print(f"register {user:<6} {pwd:<14} -> FAILED (WeakPasswordError)")
            for rule in e.failed_rules:
                print(f"      - {rule}")
        except UserExistsError as e:
            print(f"register {user:<6} {pwd:<14} -> FAILED (UserExistsError): {e}")
        except Exception as e:                      # catch every other exception
            print(f"register {user:<6} {pwd:<14} -> FAILED ({type(e).__name__}): {e}")

    print()
    print("=" * 70)
    print("LOGINS")
    print("=" * 70)
    for user, pwd in logins:
        try:
            login(user, pwd)
            print(f"login {user:<6} {pwd:<14} -> LOGIN SUCCESSFUL")
        except AuthenticationError as e:
            print(f"login {user:<6} {pwd:<14} -> LOGIN FAILED (AuthenticationError): {e}")
        except Exception as e:
            print(f"login {user:<6} {pwd:<14} -> LOGIN FAILED ({type(e).__name__}): {e}")

    print()
    print("=" * 70)
    print(f"CONTENTS OF {USERS_FILE}")
    print("=" * 70)
    with open(USERS_FILE, "r", encoding="utf-8") as f:
        print(f.read().rstrip())

    print()
    print("=" * 70)
    print("FOLLOW-UP B2 DATA")
    print("=" * 70)
    meera_hash = load_users()["meera"]
    print("meera's full stored hash        :", meera_hash)
    print("First 10 characters of the hash :", meera_hash[:10])
    print("sha256('Tr!cky99Pass')          :", hash_password("Tr!cky99Pass"))
    print("sha256('tr!cky99pass')          :", hash_password("tr!cky99pass"))
    print("Hashes equal?                   :",
          hash_password("Tr!cky99Pass") == hash_password("tr!cky99pass"))


if __name__ == "__main__":
    main()
