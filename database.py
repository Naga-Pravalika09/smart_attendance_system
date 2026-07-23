import mysql.connector

MYSQL_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "Naga1234!",  
    "database": "attendance_db"
}

def get_db():
    return mysql.connector.connect(**MYSQL_CONFIG)

def init_db():
    try:
        conn = get_db()
        cur = conn.cursor()
        cur.execute('''CREATE TABLE IF NOT EXISTS attendance (
            id INT AUTO_INCREMENT PRIMARY KEY,
            student_name VARCHAR(100),
            date DATE,
            time TIME,
            status VARCHAR(20) DEFAULT "Present"
        )''')
        conn.commit()
        conn.close()
        print("Database connected successfully!")
    except Exception as e:
        print(f"Database error: {e}")