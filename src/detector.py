

def detect_objects(drone_events):
    detected_events = []

    for event in drone_events:
        description = event["description"].lower()
        detected_objects = []

        if "truck" in description:
            detected_objects.append({
                "object": "truck",
                "confidence": 0.95
            })

        if "car" in description:
            detected_objects.append({
                "object": "car",
                "confidence": 0.92
            })

        if "person" in description or "people" in description:
            detected_objects.append({
                "object": "person",
                "confidence": 0.90
            })

        result = {
            "frame_id": event["frame_id"],
            "timestamp": event["timestamp"],
            "location": event["location"],
            "altitude": event["altitude"],
            "description": event["description"],
            "detected_objects": detected_objects
        }

        detected_events.append(result)

    return detected_events


if __name__ == "__main__":
    from src.simulator import generate_drone_data

    events = generate_drone_data()
    results = detect_objects(events)

    print("\nOBJECT DETECTION RESULTS\n")

    for result in results:
        print("Frame:", result["frame_id"])
        print("Description:", result["description"])

        for item in result["detected_objects"]:
            print(
                "Object:", item["object"],
                "| Illustrative score:", item["confidence"]
            )

        print("-" * 40)
