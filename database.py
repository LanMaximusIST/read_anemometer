import sqlite3

def init_db():
    conn = sqlite3.connect("weather.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS weather (
        time TEXT,
        temperature REAL,
        humidity REAL,
        pressure REAL,
        wind_speed REAL,
        heat_index REAL,
        wbgt REAL
    )
    """)

    conn.commit()
    conn.close()


def insert_data(data):
    conn = sqlite3.connect("weather.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO weather VALUES (?, ?, ?, ?, ?, ?, ?)
    """, data)

    conn.commit()
    conn.close()