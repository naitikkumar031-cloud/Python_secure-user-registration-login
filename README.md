# 🔐 Secure User Registration and Login (P5-Q31)

## 📋 Course & Exam Details

- **Student Name:** Naitik Kumar
- **Registration ID:** GF202573108
- **Group:** P5
- **Question Set:** P5-Q31
- **Course:** Python Application Programming (CSU1162 / CSU1162P) — End-Term Practical Examination
- **Institution:** Shoolini University · B.Tech CSE (AI) 2025

## 📖 Problem Statement

A student club portal must reject weak passwords and must never store passwords in plain text. The program validates passwords against security rules, registers new users, and authenticates logins using SHA-256 hashes.

**Concepts Tested:** Operators & Strings · Sets · Custom Exceptions · Modules (`hashlib`, `os`) · File Handling

## ✨ Features

- **`validate_password(username, password)`** checks all security constraints and raises `WeakPasswordError` listing **every** failed rule:
  - Length of at least 8 characters
  - At least one uppercase letter, one lowercase letter, and one digit
  - At least one special character from `{'!', '@', '#', '$', '%', '^', '&', '*'}`
  - Must not contain the username (case-insensitive)
  - Must not exist in the common-passwords set
- **`register(username, password)`** raises `UserExistsError` for duplicate usernames; otherwise stores `username,sha256_hash` in `users.txt`.
- **`login(username, password)`** hashes the entered password and verifies it against the stored SHA-256 digest, raising `AuthenticationError` on failure.
- **Custom Exceptions:** `WeakPasswordError`, `UserExistsError`, and `AuthenticationError`.
- **Zero Plain-Text Storage:** Raw passwords are never written to disk.

## 📂 Files

| File | Description |
|---|---|
| `GF202573108_P5-Q31.ipynb` | Jupyter Notebook with problem statement, code, executed output, extra tests, and answers to B1 and B2 |
| `GF202573108_P5-Q31.py` | Standalone Python script version of the program |

## 🛠 Tech Stack & Libraries Used

- **Language:** Python 3.12
- **Environment:** Jupyter Notebook / VS Code
- **Libraries:** `hashlib`, `os` (Python Standard Library — no external packages required)

## 🚀 How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/naitikkumar031-cloud/Python_secure-user-registration-login.git
   cd Python_secure-user-registration-login
   ```

2. **Run the Python script:**
   ```bash
   Python_secure-user-registration-login GF202573108_P5-Q31.py
   ```

3. **Or run the Jupyter Notebook:**
   ```bash
   pip install jupyter
   jupyter notebook
   ```
   Open `GF202573108_P5-Q31.ipynb` and select **Restart & Run All**.

> **Note:** `users.txt` is automatically deleted and recreated at the start of every run so results are repeatable.

## 📊 Results Summary

### Registration Tests

| Registration | Result | Rule(s) Broken |
|---|---|---|
| `riya` / `Riya@2026` | ❌ Failed | Contains the username |
| `karan` / `Qwerty123` | ❌ Failed | No special character |
| `meera` / `M3era#Secure` | ✅ Success | – |
| `ajay` / `admin@123` | ❌ Failed | No uppercase letter; common password |
| `meera` / `Another#Pass9` | ❌ Failed (`UserExistsError`) | Username already exists |
| `dev` / `Dev$2k` | ❌ Failed | Length under 8; contains the username |
| `sam` / `Tr!cky99Pass` | ✅ Success | – |

### Login Tests

| Login | Result |
|---|---|
| `meera` / `M3era#Secure` | ✅ Successful |
| `sam` / `tr!cky99pass` | ❌ Failed (password is case-sensitive, so the hash differs) |

**First 10 characters of `meera`'s stored hash:** `32407d2cd2`

**Final `users.txt`:**
```text
meera,32407d2cd24e2e42dec65e45ac2015f29a085c053b27030e3f88bbd64305df39
sam,40e1c37fcf82b83a9bf61225fb55f6bd011779ee11ec4ea747f7bc3e07593b58
```

## 🔒 Security Note on Hashing

Unsalted SHA-256 is used here to satisfy the exam specification for `hashlib`. In production systems, passwords should always be hashed using a salted, computationally slow key-derivation function such as **Argon2**, **bcrypt**, or **PBKDF2**.

## 👤 Author

**Naitik Kumar** — [@naitikkumar031-cloud](https://github.com)  
B.Tech CSE (AI) 2025, Shoolini University · Registration ID: `GF202573108` · Group `P5`

