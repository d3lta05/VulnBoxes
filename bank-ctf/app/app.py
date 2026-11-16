"""
Sunk Cost Savings & Loan - online banking portal
INTENTIONALLY VULNERABLE. For CTF / training use only. Never expose to the internet.
"""
import os
import sqlite3
import subprocess

from flask import (Flask, redirect, render_template, request, session,
                   url_for, send_from_directory)

import config

app = Flask(__name__)
app.secret_key = config.SECRET_KEY


def db():
    con = sqlite3.connect(config.DB_PATH)
    con.row_factory = sqlite3.Row
    return con


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/robots.txt")
def robots():
    return send_from_directory(app.static_folder, "robots.txt", mimetype="text/plain")


# ---------------------------------------------------------------------------
# VULN #1: SQL injection in the login form.
# User input is pasted straight into the query string.
# ---------------------------------------------------------------------------
@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        query = ("SELECT id, username, full_name, role FROM users "
                 f"WHERE username = '{username}' AND password = '{password}'")
        try:
            row = db().execute(query).fetchone()
        except sqlite3.Error as e:
            # Verbose errors make the bug easy to spot. That's the point.
            error = f"Database error: {e}"
            row = None
        if row:
            session["user_id"] = row["id"]
            session["username"] = row["username"]
            session["full_name"] = row["full_name"]
            session["role"] = row["role"]
            return redirect(url_for("dashboard"))
        if not error:
            error = "Invalid username or password."
    return render_template("login.html", error=error)


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))


@app.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        return redirect(url_for("login"))
    accounts = db().execute(
        "SELECT acct_number, acct_type, balance FROM accounts WHERE user_id = ?",
        (session["user_id"],)).fetchall()
    return render_template("dashboard.html", accounts=accounts)


# ---------------------------------------------------------------------------
# VULN #2: OS command injection in the admin "branch connectivity" tool.
# The host field goes straight into a shell command.
# ---------------------------------------------------------------------------
@app.route("/admin/tools", methods=["GET", "POST"])
def admin_tools():
    if session.get("role") != "admin":
        return render_template("denied.html"), 403
    output = None
    host = ""
    if request.method == "POST":
        host = request.form.get("host", "")
        result = subprocess.run(f"ping -c 2 -W 1 {host}", shell=True,
                                capture_output=True, text=True, timeout=15)
        output = result.stdout + result.stderr
    return render_template("tools.html", output=output, host=host)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
