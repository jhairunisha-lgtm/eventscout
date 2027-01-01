from flask import Flask, render_template, request, jsonify, session, redirect, url_for
import os
import sqlite3

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "eventscout-dev-key")

ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD")

def get_db_connection():
    conn = sqlite3.connect("eventscout.db")
    conn.row_factory = sqlite3.Row
    return conn

def create_table():
    conn = get_db_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS registrations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            event TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

create_table()

@app.route("/")
def home():
    return render_template("index.html")
@app.route("/admin", methods=["GET", "POST"])
def admin():
    if request.method == "POST":
        password = request.form.get("password")

        if ADMIN_PASSWORD and password == ADMIN_PASSWORD:
            session["admin_logged_in"] = True
            return redirect(url_for("admin"))

        return render_template("login.html", error="Wrong password!")

    if not session.get("admin_logged_in"):
        return render_template("login.html")

    conn = get_db_connection()
    registrations = conn.execute(
        "SELECT * FROM registrations ORDER BY id DESC"
    ).fetchall()
    conn.close()

    return render_template("admin.html", registrations=registrations)
@app.route("/register", methods=["POST"])
def register():
    data = request.json

    name = data.get("name")
    email = data.get("email")
    event = data.get("event")

    conn = get_db_connection()
    conn.execute(
        "INSERT INTO registrations (name, email, event) VALUES (?, ?, ?)",
        (name, email, event)
    )
    conn.commit()
    conn.close()

    return jsonify({"message": "Registration Successful!"})

if __name__ == "__main__":
    app.run(debug=True)
