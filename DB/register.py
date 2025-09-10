import sqlite3

def register_user(username, password, role):
    conn = sqlite3.connect('school_management.db')
    cursor = conn.cursor()

    cursor.execute('''
        INSERT INTO users (username, password, role)
        VALUES (?, ?, ?)
    ''', (username, password, role))

    conn.commit()
    conn.close()

# Register three users with different roles
register_user('admin_user', 'admin_password', 'admin')
register_user('professor_user', 'professor_password', 'professor')
register_user('student_user', 'student_password', 'student')
