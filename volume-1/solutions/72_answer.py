import sqlite3
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE q(state TEXT)")
rows = [("wait",), ("done",), ("wait",)]
db.executemany("INSERT INTO q VALUES (?)", rows)
sql = "SELECT count(*) FROM q WHERE state=?"
print(db.execute(sql, ("wait",)).fetchone()[0])
db.close()
