
from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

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
