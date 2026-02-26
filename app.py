from flask import Flask, request, render_template
import sqlite3

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        try:
            name = request.form["name"]
            email = request.form["email"]
            message = request.form["message"]

            conn = sqlite3.connect("/tmp/messages.db")
            conn.execute("""
                CREATE TABLE IF NOT EXISTS contact (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    email TEXT NOT NULL,
                    message TEXT NOT NULL
                )
            """)

            conn.execute(
                "INSERT INTO contact (name, email, message) VALUES (?, ?, ?)",
                (name, email, message),
            )

            conn.commit()
            conn.close()

            return "Message saved!"

        except Exception as e:
            return f"Error: {str(e)}"

    return render_template("contact.html")
