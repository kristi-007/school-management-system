import sqlite3

def create_database():
    # Connect to SQLite database (it will create the file if it doesn't exist)
    conn = sqlite3.connect('school_management.db')
    cursor = conn.cursor()

    # Create a table for users with a role field (student, professor, admin)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL
        )
    ''')

    conn.commit()
    conn.close()

create_database()
