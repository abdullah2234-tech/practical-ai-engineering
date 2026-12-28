import sqlite3
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE log(id INTEGER PRIMARY KEY, tag TEXT)")
db.execute("INSERT INTO log(tag) VALUES (?)", ("owner's review",))
db.commit()
print(db.execute("SELECT * FROM log").fetchall())
db.close()
