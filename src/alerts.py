

def generate_alerts(detected_events):
    alerts = []

    for event in detected_events:
        detected_objects = event["detected_objects"]
        timestamp = event["timestamp"]
        location = event["location"]

        object_names = [
            item["object"] for item in detected_objects
        ]

        if (
            "person" in object_names
            and location.lower() == "main gate"
            and timestamp.startswith("00:")
        ):
            person_detection = next(
                item for item in detected_objects
                if item["object"] == "person"
            )

            alert = {
                "frame_id": event["frame_id"],
                "timestamp": timestamp,
                "location": location,
                "alert_type": "Suspicious Presence",
                "severity": "High",
                "confidence": person_detection["confidence"],
                "message": (
                    f"Person detected near {location} "
                    f"at {timestamp}. Security review required."
                )
            }

            alerts.append(alert)

    return alerts


if __name__ == "__main__":
    from src.simulator import generate_drone_data
    from src.detector import detect_objects

    events = generate_drone_data()
    detected_events = detect_objects(events)
    alerts = generate_alerts(detected_events)

    print("\nSECURITY ALERTS\n")

    for alert in alerts:
        print("Alert:", alert["message"])
        print("Severity:", alert["severity"])
        print("Confidence:", alert["confidence"])
        print("-" * 40)
