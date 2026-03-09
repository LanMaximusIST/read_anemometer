import time
import serial
import statistics
from datetime import datetime

from calculations import (
    heat_index_celsius,
    wind_chill_celsius,
    wbgt_indoor_estimated
)
from database import init_db, insert_data

init_db()

SERIAL_PORT = "/dev/ttyUSB1"
BAUD_RATE = 9600

ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)

buffer_wind_speed = []
buffer_wind_dir = []
buffer_temp = []
buffer_hum = []
buffer_pressure = []

print("Reading live sensor data...\n")

while True:
    try:
        line = ser.readline().decode("ascii", errors="ignore").strip()

        if not line:
            time.sleep(1)
            continue

        parts = line.split()

        # Expected format:
        # wind_speed wind_dir temperature humidity pressure
        # Example:
        # 0.00 349.1 24.5 61.5 600.0
        if len(parts) < 5:
            print(f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}, Invalid data: {line}")
            time.sleep(1)
            continue

        wind_speed = float(parts[0])   # m/s
        wind_dir = float(parts[1])     # degrees
        temperature = float(parts[2])  # C
        humidity = float(parts[3])     # %
        pressure = float(parts[4])     # hPa (assuming)

        heat_stress = heat_index_celsius(temperature, humidity)
        wind_chill = wind_chill_celsius(temperature, wind_speed)
        wbgt_value = wbgt_indoor_estimated(temperature, humidity)

        heat_stress_display = f"{heat_stress:.1f}" if heat_stress is not None else "--"
        wind_chill_display = f"{wind_chill:.1f}" if wind_chill is not None else "--"

        print(
            f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}, "
            f"Wind Speed: {wind_speed:.1f} m/s | "
            f"Wind Dir: {wind_dir:.1f} | "
            f"Temp: {temperature:.1f}C | "
            f"Humidity: {humidity:.1f}% | "
            f"Pressure: {pressure:.1f} hPa | "
            f"Heat Stress Index: {heat_stress_display} | "
            f"Wind Chill: {wind_chill_display} | "
            f"WBGT: {wbgt_value:.1f}"
        )

        buffer_wind_speed.append(wind_speed)
        buffer_wind_dir.append(wind_dir)
        buffer_temp.append(temperature)
        buffer_hum.append(humidity)
        buffer_pressure.append(pressure)

        # Save average every 60 samples
        if len(buffer_temp) >= 60:
            avg_wind_speed = round(statistics.mean(buffer_wind_speed), 1)
            avg_wind_dir = round(statistics.mean(buffer_wind_dir), 1)
            avg_temp = round(statistics.mean(buffer_temp), 1)
            avg_hum = round(statistics.mean(buffer_hum), 1)
            avg_pressure = round(statistics.mean(buffer_pressure), 1)

            avg_heat_stress = heat_index_celsius(avg_temp, avg_hum)
            avg_wind_chill = wind_chill_celsius(avg_temp, avg_wind_speed)
            avg_wbgt = wbgt_indoor_estimated(avg_temp, avg_hum)

            data = (
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                avg_wind_speed,
                avg_wind_dir,
                avg_temp,
                avg_hum,
                avg_pressure,
                avg_heat_stress,
                avg_wind_chill,
                avg_wbgt
            )

            insert_data(data)

            avg_heat_stress_display = f"{avg_heat_stress:.1f}" if avg_heat_stress is not None else "--"
            avg_wind_chill_display = f"{avg_wind_chill:.1f}" if avg_wind_chill is not None else "--"

            print(
                f"AVERAGE LOGGED -> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}, "
                f"Wind Speed: {avg_wind_speed:.1f} m/s | "
                f"Wind Dir: {avg_wind_dir:.1f} | "
                f"Temp: {avg_temp:.1f}C | "
                f"Humidity: {avg_hum:.1f}% | "
                f"Pressure: {avg_pressure:.1f} hPa | "
                f"Heat Stress Index: {avg_heat_stress_display} | "
                f"Wind Chill: {avg_wind_chill_display} | "
                f"WBGT: {avg_wbgt:.1f}"
            )

            buffer_wind_speed.clear()
            buffer_wind_dir.clear()
            buffer_temp.clear()
            buffer_hum.clear()
            buffer_pressure.clear()

        time.sleep(1)

    except Exception as e:
        print("Error reading sensor:", e)
        time.sleep(1)