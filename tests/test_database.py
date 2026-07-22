from core.database import DatabaseManager

db = DatabaseManager()

db.initialize()

db.execute(
    """
    INSERT INTO notes(title, content)
    VALUES(?, ?)
    """,
    ("First Note", "Hello Jarvis!")
)

rows = db.fetch_all("SELECT * FROM notes")

print()

for row in rows:
    print(dict(row))

db.close()