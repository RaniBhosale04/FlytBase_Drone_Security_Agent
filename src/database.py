

import sqlite3
import os

DB_PATH = "data/drone_security.db"


def get_connection():
    os.makedirs("data", exist_ok=True)
    connection = sqlite3.connect(DB_PATH)
    return connection


def create_tables():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS frames (
            frame_id INTEGER PRIMARY KEY,
            timestamp TEXT,
            location TEXT,
            altitude INTEGER,
            description TEXT,
            detected_objects TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS alerts (
            alert_id INTEGER PRIMARY KEY AUTOINCREMENT,
            frame_id INTEGER,
            timestamp TEXT,
            location TEXT,
            alert_type TEXT,
            severity TEXT,
            message TEXT
        )
    """)

    connection.commit()
    connection.close()

    print("Database tables created successfully!")


def save_events(detected_events, security_alerts):
    connection = get_connection()
    cursor = connection.cursor()

    for event in detected_events:

        object_names = [
            item["object"]
            for item in event["detected_objects"]
        ]

        cursor.execute("""
            INSERT OR REPLACE INTO frames
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            event["frame_id"],
            event["timestamp"],
            event["location"],
            event["altitude"],
            event["description"],
            ", ".join(object_names)
        ))

    for alert in security_alerts:

        cursor.execute("""
            INSERT INTO alerts
            (frame_id, timestamp, location,
             alert_type, severity, message)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            alert["frame_id"],
            alert["timestamp"],
            alert["location"],
            alert["alert_type"],
            alert["severity"],
            alert["message"]
        ))

    connection.commit()
    connection.close()

    print("Drone events and alerts saved successfully!")


def get_all_frames():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM frames ORDER BY frame_id")
    records = cursor.fetchall()

    connection.close()
    return records


def search_by_object(object_name):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM frames WHERE detected_objects LIKE ?",
        (f"%{object_name}%",)
    )

    records = cursor.fetchall()
    connection.close()

    return records


def get_all_alerts():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM alerts ORDER BY alert_id")
    records = cursor.fetchall()

    connection.close()
    return records


if __name__ == "__main__":
    from src.simulator import generate_drone_data
    from src.detector import detect_objects
    from src.alerts import generate_alerts

    events = generate_drone_data()
    detected_events = detect_objects(events)
    security_alerts = generate_alerts(detected_events)

    create_tables()

    # Clear old alerts before saving fresh results.
    connection = get_connection()
    connection.execute("DELETE FROM alerts")
    connection.commit()
    connection.close()

    save_events(detected_events, security_alerts)

    print("\nSTORED FRAMES:")

    for frame in get_all_frames():
        print(frame)

    print("\nSTORED ALERTS:")

    for alert in get_all_alerts():
        print(alert)
