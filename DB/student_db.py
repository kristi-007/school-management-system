import sqlite3

def create_students_table():
    conn = sqlite3.connect('school_management.db')
    cursor = conn.cursor()

    # Create the students table if it doesn't exist
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER UNIQUE,  -- Ensuring one student per user
            full_name TEXT,
            birthday TEXT,
            number TEXT,
            email TEXT,
            address TEXT,
            city TEXT,
            fathers_name TEXT,
            hobbies TEXT,
            FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE
        )
    ''')

    conn.commit()
    conn.close()

create_students_table()
