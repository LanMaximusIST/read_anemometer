# sensor_reader.py
import time, serial
from datetime import datetime
from calculations import heat_index_celsius, wbgt
from database import init_db, insert_data

import statistics

init_db()

# Configure your serial port here
SERIAL_PORT = "/dev/ttyUSB0"  # adjust if needed
BAUD_RATE = 9600

ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)

buffer_temp = []
buffer_hum = []
buffer_pressure = []
buffer_wind = []

while True:
    try:
        line = ser.readline().decode('ascii').strip()
        if line:
            parts = line.split()
            # Assuming format: wind_speed temp humidity pressure
            # Example: 0.00 25.7 45.0 1013.2
            wind_speed = float(parts[0])
            temperature = float(parts[1])
            humidity = float(parts[2])
            pressure = float(parts[3])

            buffer_temp.append(temperature)
            buffer_hum.append(humidity)
            buffer_pressure.append(pressure)
            buffer_wind.append(wind_speed)

            # Every 60 seconds, log average
            if len(buffer_temp) >= 60:
                avg_temp = round(statistics.mean(buffer_temp), 1)
                avg_hum = round(statistics.mean(buffer_hum), 1)
                avg_pressure = round(statistics.mean(buffer_pressure), 1)
                avg_wind = round(statistics.mean(buffer_wind), 1)

                avg_heat_index = heat_index_celsius(avg_temp, avg_hum)
                avg_wbgt = wbgt(avg_temp, avg_hum)

                data = (
                    datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    avg_temp,
                    avg_hum,
                    avg_pressure,
                    avg_wind,
                    avg_heat_index,
                    avg_wbgt
                )

                insert_data(data)
                print("Logged:", data)

                buffer_temp.clear()
                buffer_hum.clear()
                buffer_pressure.clear()
                buffer_wind.clear()

        time.sleep(1)

    except Exception as e:
        print("Error reading sensor:", e)
        time.sleep(1)