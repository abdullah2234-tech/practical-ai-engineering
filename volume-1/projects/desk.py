"""Local proposal log for invented requests. No external actions."""
import json
import sqlite3
import sys
from router import HOME, route

def open_log(path):
    db = sqlite3.connect(path)
    db.execute("CREATE TABLE IF NOT EXISTS events("
               "id INTEGER PRIMARY KEY, request TEXT, "
               "proposal TEXT, score REAL, decision TEXT)")
    return db

def review(db, model, text, consent):
    label, score = route(model, text)
    allowed = label in {"build", "fix", "test"}
    decision = "accepted" if allowed and consent == "yes" else "hold"
    with db:
        db.execute("INSERT INTO events(request, proposal, score, "
                   "decision) VALUES (?, ?, ?, ?)",
                   (text, label, score, decision))
    return label, score, decision

if __name__ == "__main__":
    model = json.loads((HOME / "router.json").read_text(encoding="utf8"))
    db = open_log(HOME / "practice.sqlite")
    try:
        text = " ".join(sys.argv[1:]) or input("Invented request? ")
        print("Proposal", route(model, text))
        choice = input("Accept this route? Type yes or no: ")
        print(review(db, model, text, choice))
        print("Rows", db.execute("SELECT count(*) FROM events").fetchone()[0])
    finally:
        db.close()
