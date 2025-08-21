from connection import DB
db = DB()

query = """
    CREATE TABLE IF NOT EXISTS student (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        rollno INTEGER,
        marks  INTEGER,
        grade TEXT
    )
"""

db.run(query)