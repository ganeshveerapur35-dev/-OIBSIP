import sqlite3

def init_db():
    conn = sqlite3.connect("bmi_data.db")
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS stats 
        (id INTEGER PRIMARY KEY, date TEXT, weight REAL, height REAL, bmi REAL)''')
    conn.commit()
    return conn

def save_entry(conn, date, weight, height, bmi):
    cursor = conn.cursor()
    cursor.execute("INSERT INTO stats (date, weight, height, bmi) VALUES (?, ?, ?, ?)", 
                   (date, weight, height, bmi))
    conn.commit()

def get_history(conn):
    cursor = conn.cursor()
    cursor.execute("SELECT date, bmi FROM stats ORDER BY id DESC LIMIT 10")
    return cursor.fetchall()