import time
from datetime import datetime
import serial
from calculations import heat_index_celsius, wbgt
from database import init_db, insert_data
import math

# --- Initialize database ---
init_db()

# --- Serial port settings ---
ser = serial.Serial('/dev/ttyUSB0', baudrate=9600, timeout=1)

# --- Parameters ---
sample_interval = 5    # seconds between each raw reading
log_interval = 60      # log average every 1 minute

while True:
    temp_list = []
    hum_list = []
    pres_list = []
    wind_list = []

    start_time = time.time()

    while time.time() - start_time < log_interval:
        line = ser.readline().decode(errors='ignore').strip()
        if not line:
            continue

        try:
            # Split by whitespace
            parts = line.split()
            if len(parts) < 5:
                continue  # ignore incomplete lines

            # Parse sensor values
            u = float(parts[0])
            v = float(parts[1])
            temperature = float(parts[2])
            humidity = float(parts[3])
            pressure = float(parts[4])

            # Calculate wind speed from U & V
            wind_speed = math.sqrt(u**2 + v**2)

            # Append to lists for averaging
            temp_list.append(temperature)
            hum_list.append(humidity)
            pres_list.append(pressure)
            wind_list.append(wind_speed)

        except Exception as e:
            print("Parse error:", e)
            continue

        time.sleep(sample_interval)

    # --- Calculate averages ---
    avg_temp = sum(temp_list) / len(temp_list)
    avg_hum = sum(hum_list) / len(hum_list)
    avg_pres = sum(pres_list) / len(pres_list)
    avg_wind = sum(wind_list) / len(wind_list)

    # --- Calculate Heat Index and WBGT ---
    avg_heat_index = heat_index_celsius(avg_temp, avg_hum)
    avg_wbgt = wbgt(avg_temp, avg_hum)

    # --- Prepare tuple ---
    data = (
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        round(avg_temp, 2),
        round(avg_hum, 2),
        round(avg_pres, 2),
        round(avg_wind, 2),
        round(avg_heat_index, 2),
        round(avg_wbgt, 2)
    )

    # --- Insert into database ---
    insert_data(data)
    print("Logged average for last minute:", data)