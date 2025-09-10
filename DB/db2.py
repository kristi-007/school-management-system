import sqlite3

def initialize_database():
    conn = sqlite3.connect("school_management.db")
    cursor = conn.cursor()
    
    # Create Courses Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS courses (
            course_id INTEGER PRIMARY KEY AUTOINCREMENT,
            course_name TEXT UNIQUE NOT NULL,
            description TEXT,
            professor_username TEXT NOT NULL,
            FOREIGN KEY (professor_username) REFERENCES users(username)
        )
    ''')
    
    # Create Enrollments Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS enrollments (
            enrollment_id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_username TEXT NOT NULL,
            course_id INTEGER NOT NULL,
            FOREIGN KEY (student_username) REFERENCES users(username),
            FOREIGN KEY (course_id) REFERENCES courses(course_id)
        )
    ''')
    
    # Create Attendance Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS attendance (
            attendance_id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_username TEXT NOT NULL,
            course_id INTEGER NOT NULL,
            date TEXT NOT NULL,
            reason TEXT,
            FOREIGN KEY (student_username) REFERENCES users(username),
            FOREIGN KEY (course_id) REFERENCES courses(course_id)
        )
    ''')
    
    # Create Grades Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS grades (
            grade_id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_username TEXT NOT NULL,
            course_id INTEGER NOT NULL,
            grade TEXT NOT NULL,
            FOREIGN KEY (student_username) REFERENCES users(username),
            FOREIGN KEY (course_id) REFERENCES courses(course_id)
        )
    ''')
    
    conn.commit()
    conn.close()
    print("Database tables initialized successfully.")

# Run the function to initialize the database
initialize_database()
