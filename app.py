from flask import Flask, render_template, jsonify
import sqlite3
import pandas as pd
from datetime import datetime, timedelta

app = Flask(__name__)

DB_FILE = "weather.db"


def get_last_hour_data():
    conn = sqlite3.connect(DB_FILE)
    df = pd.read_sql_query("SELECT * FROM weather", conn)
    conn.close()

    if df.empty:
        return df

    df["time"] = pd.to_datetime(df["time"], errors="coerce")
    one_hour_ago = datetime.now() - timedelta(hours=1)
    df = df[df["time"] >= one_hour_ago]

    return df


@app.route("/")
def dashboard():
    df = get_last_hour_data()
    if df.empty:
        return "No data yet"

    latest = df.iloc[-1]

    return render_template(
        "index.html",
        wind_speed=round(latest["wind_speed"], 2),
        wind_dir=round(latest["wind_dir"], 2),
        temperature=round(latest["temperature"], 2),
        humidity=round(latest["humidity"], 2),
        pressure=round(latest["pressure"], 2),
        heat_stress_index=latest["heat_stress_index"] if pd.notna(latest["heat_stress_index"]) else "--",
        wind_chill=latest["wind_chill"] if pd.notna(latest["wind_chill"]) else "--",
        wbgt=round(latest["wbgt"], 2),
    )


@app.route("/data")
def data():
    df = get_last_hour_data()
    if df.empty:
        return jsonify({
            "time": [],
            "wind_speed": [],
            "wind_dir": [],
            "temperature": [],
            "humidity": [],
            "pressure": [],
            "heat_stress_index": [],
            "wind_chill": [],
            "wbgt": []
        })

    return jsonify({
        "time": df["time"].dt.strftime("%H:%M:%S").tolist(),
        "wind_speed": df["wind_speed"].round(2).tolist(),
        "wind_dir": df["wind_dir"].round(2).tolist(),
        "temperature": df["temperature"].round(2).tolist(),
        "humidity": df["humidity"].round(2).tolist(),
        "pressure": df["pressure"].round(2).tolist(),
        "heat_stress_index": df["heat_stress_index"].tolist(),
        "wind_chill": df["wind_chill"].tolist(),
        "wbgt": df["wbgt"].round(2).tolist(),
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)