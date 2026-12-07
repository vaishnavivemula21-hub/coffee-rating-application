from flask import Flask, render_template, redirect, url_for
import sqlite3
from pathlib import Path

app = Flask(__name__)
DATABASE = Path(__file__).with_name("coffee_ratings.db")

COFFEES = [
    ("espresso", "Espresso", "A strong, rich shot of coffee.", "☕"),
    ("cappuccino", "Cappuccino", "Espresso with steamed milk and foam.", "🥛"),
    ("latte", "Latte", "Smooth espresso with plenty of steamed milk.", "🤎"),
    ("americano", "Americano", "Espresso topped with hot water.", "🖤"),
    ("mocha", "Mocha", "Coffee blended with chocolate and milk.", "🍫"),
]

def get_db():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection

def initialize_database():
    with get_db() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS coffee_votes (
                coffee_id TEXT PRIMARY KEY,
                votes INTEGER NOT NULL DEFAULT 0
            )
        """)
        for coffee_id, *_ in COFFEES:
            db.execute(
                "INSERT OR IGNORE INTO coffee_votes (coffee_id, votes) VALUES (?, 0)",
                (coffee_id,)
            )

@app.route("/")
def home():
    with get_db() as db:
        vote_rows = db.execute(
            "SELECT coffee_id, votes FROM coffee_votes"
        ).fetchall()
    vote_counts = {row["coffee_id"]: row["votes"] for row in vote_rows}
    coffee_items = [
        {
            "id": coffee_id,
            "name": name,
            "description": description,
            "emoji": emoji,
            "votes": vote_counts.get(coffee_id, 0),
        }
        for coffee_id, name, description, emoji in COFFEES
    ]
    return render_template("index.html", coffees=coffee_items)

@app.post("/vote/<coffee_id>")
def vote(coffee_id):
    valid_ids = {coffee[0] for coffee in COFFEES}
    if coffee_id in valid_ids:
        with get_db() as db:
            db.execute(
                "UPDATE coffee_votes SET votes = votes + 1 WHERE coffee_id = ?",
                (coffee_id,)
            )
    return redirect(url_for("home"))

if __name__ == "__main__":
    initialize_database()
    app.run(debug=True)
