import sqlite3

def connect_database():
    conn = sqlite3.connect('criminal_eye_db.db')
    return conn

def create_table():
    conn = connect_database()
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS eye_data (
                        id INTEGER PRIMARY KEY,
                        criminal_id INTEGER NOT NULL,
                        feature_vector BLOB NOT NULL,
                        image_path TEXT NOT NULL)''')
    conn.commit()
    conn.close()
