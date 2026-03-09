# sensor_reader.py
import time
import serial
import statistics
from datetime import datetime

from calculations import (
    heat_index_celsius,
    wind_chill_celsius,
    wbgt_indoor_estimated,
)
from database import init_db, insert_data

init_db()

SERIAL_PORT = "/dev/ttyUSB0"
BAUD_RATE = 9600

ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)

buffer_temp = []
buffer_hum = []
buffer_pressure = []
buffer_wind = []

print(
    f"{'Time':<10} {'Temp':>6} {'Hum':>6} {'Wind':>8} {'Pressure':>10} "
    f"{'HeatIndex':>11} {'WindChill':>11} {'WBGT':>8}"
)
print("-" * 80)

while True:
    try:
        line = ser.readline().decode("ascii", errors="ignore").strip()

        if line:
            print("RAW:", line)
            parts = line.split()

            if len(parts) < 4:
                print("Skipping invalid line:", parts)
                time.sleep(1)
                continue

            # Expected format:
            # wind_speed temp humidity pressure
            # Example: 0.00 25.7 45.0 1013.2
            wind_speed = float(parts[0])     # assumed km/h
            temperature = float(parts[1])
            humidity = float(parts[2])
            pressure = float(parts[3])

            buffer_temp.append(temperature)
            buffer_hum.append(humidity)
            buffer_pressure.append(pressure)
            buffer_wind.append(wind_speed)

            if len(buffer_temp) >= 60:
                avg_temp = round(statistics.mean(buffer_temp), 1)
                avg_hum = round(statistics.mean(buffer_hum), 1)
                avg_pressure = round(statistics.mean(buffer_pressure), 1)
                avg_wind = round(statistics.mean(buffer_wind), 1)

                avg_heat_index = heat_index_celsius(avg_temp, avg_hum)
                avg_wind_chill = wind_chill_celsius(avg_temp, avg_wind)
                avg_wbgt = wbgt_indoor_estimated(avg_temp, avg_hum)

                data = (
                    datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    avg_temp,
                    avg_hum,
                    avg_pressure,
                    avg_wind,
                    avg_heat_index if avg_heat_index is not None else avg_temp,
                    avg_wind_chill if avg_wind_chill is not None else avg_temp,
                    avg_wbgt,
                )

                insert_data(data)

                heat_index_display = f"{avg_heat_index:.1f}" if avg_heat_index is not None else "--"
                wind_chill_display = f"{avg_wind_chill:.1f}" if avg_wind_chill is not None else "--"

                print(
                    f"{datetime.now().strftime('%H:%M:%S'):<10} "
                    f"{avg_temp:>6.1f} "
                    f"{avg_hum:>6.1f} "
                    f"{avg_wind:>8.1f} "
                    f"{avg_pressure:>10.1f} "
                    f"{heat_index_display:>11} "
                    f"{wind_chill_display:>11} "
                    f"{avg_wbgt:>8.1f}"
                )

                buffer_temp.clear()
                buffer_hum.clear()
                buffer_pressure.clear()
                buffer_wind.clear()

        time.sleep(1)

    except Exception as e:
        print("Error reading sensor:", e)
        time.sleep(1)