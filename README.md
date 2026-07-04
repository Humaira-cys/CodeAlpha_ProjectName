# SQL Injection Detection Project

## Overview
This project demonstrates a vulnerable Flask login application where a SQL Injection attack is possible, in order to explain the cause of the vulnerability and how to prevent it.

## Tech Stack
- Python
- Flask
- SQLite3
- PyCryptodome (AES-256 encryption)

## How to Run
1. Clone/download the repository
2. Install libraries: `pip install flask pycryptodome`
3. Vulnerable version: `python app.py` → `http://127.0.0.1:5000`
4. Secure version: `python app_secure.py` → `http://127.0.0.1:5001`

## Vulnerability
The login query is built using string concatenation:
```python
query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"