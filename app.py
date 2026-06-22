from flask import Flask, render_template
import requests
import sqlite3

app = Flask(__name__)

# Database setup
def init_db():
    conn = sqlite3.connect("quotes.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS quotes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            quote TEXT NOT NULL,
            author TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()

# Save quote to database
def save_quote(quote, author):
    conn = sqlite3.connect("quotes.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO quotes (quote, author) VALUES (?, ?)",
        (quote, author)
    )

    conn.commit()
    conn.close()

# Home page
@app.route("/")
def home():
    try:
        response = requests.get(
            "https://dummyjson.com/quotes/random",
            timeout=5
        )

        data = response.json()

        quote = data["quote"]
        author = data["author"]

        save_quote(quote, author)

        return render_template(
            "index.html",
            quote=quote,
            author=author
        )

    except Exception as e:
        return f"Error fetching quote: {e}"

# History page
@app.route("/history")
def history():
    conn = sqlite3.connect("quotes.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT quote, author FROM quotes ORDER BY id DESC"
    )

    quotes = cursor.fetchall()

    conn.close()

    return render_template(
        "history.html",
        quotes=quotes
    )

if __name__ == "__main__":
    init_db()
    app.run(debug=True)