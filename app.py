from flask import Flask, request, render_template
import sqlite3

app = Flask(__name__)

@app.route('/')

def home():
    return render_template('index.html')


conn = sqlite3.connect("messages.db")
conn.execute("""
    CREATE TABLE IF NOT EXISTS contact (
        name TEXT NOT NULL,
        email TEXT NOT NULL,
        message TEXT NOT NULL
    )
    """)
conn.close()

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        message = request.form["message"]

        conn = sqlite3.connect("messages.db")
        conn.execute("""
            CREATE TABLE IF NOT EXISTS contact (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL,
    message TEXT NOT NULL
)
""")
        conn.commit()
        conn.close()

        return "Message saved!"

    return render_template("contact.html")

if __name__ == '__main__':
    app.run(debug=True)