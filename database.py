import sqlite3

def create_database():
    conn = sqlite3.connect("quiz.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            roll TEXT,
            email TEXT,
            score INTEGER,
            total INTEGER,
            percentage REAL
        )
    """)

    conn.commit()
    conn.close()

create_database()