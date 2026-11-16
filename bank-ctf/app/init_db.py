"""Builds the bank database at image build time."""
import secrets
import sqlite3
import sys

path = sys.argv[1] if len(sys.argv) > 1 else "/opt/bank/bank.db"
con = sqlite3.connect(path)
con.executescript("""
DROP TABLE IF EXISTS users;
DROP TABLE IF EXISTS accounts;
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    username TEXT UNIQUE,
    password TEXT,
    full_name TEXT,
    role TEXT
);
CREATE TABLE accounts (
    id INTEGER PRIMARY KEY,
    user_id INTEGER,
    acct_number TEXT,
    acct_type TEXT,
    balance REAL
);
""")

# Admin password is long and random: brute force is not the intended path.
users = [
    ("admin", secrets.token_hex(16), "Branch Administrator", "admin"),
    ("jdoe", secrets.token_hex(16), "Jane Doe", "customer"),
    ("msmith", secrets.token_hex(16), "Mark Smith", "customer"),
    ("rkhan", secrets.token_hex(16), "Rina Khan", "customer"),
]
con.executemany(
    "INSERT INTO users (username, password, full_name, role) VALUES (?,?,?,?)", users)

accounts = [
    (1, "0000-0001", "Operating Reserve", 4_200_000.00),
    (2, "4410-2231", "Checking", 1_284.17),
    (2, "4410-2232", "Savings", 9_311.50),
    (3, "4410-5507", "Checking", 52.03),
    (4, "4410-7781", "Checking", 22_870.44),
    (4, "4410-7782", "Money Market", 101_000.00),
]
con.executemany(
    "INSERT INTO accounts (user_id, acct_number, acct_type, balance) VALUES (?,?,?,?)",
    accounts)
con.commit()
con.close()
print(f"[+] database written to {path}")
