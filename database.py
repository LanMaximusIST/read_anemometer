import sqlite3

DB_FILE = "weather.db"


def init_db():
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS weather (
            time TEXT,
            temperature REAL,
            humidity REAL,
            pressure REAL,
            wind_speed REAL,
            heat_index REAL,
            wind_chill REAL,
            wbgt REAL
        )
    """)

    conn.commit()
    conn.close()


def insert_data(data):
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO weather (
            time,
            temperature,
            humidity,
            pressure,
            wind_speed,
            heat_index,
            wind_chill,
            wbgt
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, data)

    conn.commit()
    conn.close()