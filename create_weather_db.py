import sqlite3

# Connect to the SQLite database (it will be created if it doesn't exist)
conn = sqlite3.connect('weather.db')
c = conn.cursor()

# Create the 'weather' table
c.execute('''
    CREATE TABLE IF NOT EXISTS weather (
        time TEXT,
        temperature REAL,
        humidity REAL,
        pressure REAL,
        wind_speed REAL,
        heat_index REAL,
        wbgt REAL
    )
''')

# Commit the changes and close the connection
conn.commit()
conn.close()

print("Database and table 'weather' created successfully!")