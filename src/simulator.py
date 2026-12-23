
import json
import os


def generate_drone_data():

    drone_events = [

        {
            "frame_id": 1,
            "timestamp": "10:00",
            "location": "Main Gate",
            "altitude": 20,
            "description": "Blue truck near main gate",
            "object": "truck"
        },

        {
            "frame_id": 2,
            "timestamp": "10:15",
            "location": "Parking Area",
            "altitude": 25,
            "description": "Two people walking in parking area",
            "object": "person"
        },

        {
            "frame_id": 3,
            "timestamp": "12:00",
            "location": "Main Gate",
            "altitude": 20,
            "description": "White car entering property",
            "object": "car"
        },

        {
            "frame_id": 4,
            "timestamp": "00:01",
            "location": "Main Gate",
            "altitude": 22,
            "description": "Person standing near main gate at midnight",
            "object": "person"
        },

        {
            "frame_id": 5,
            "timestamp": "14:30",
            "location": "Warehouse",
            "altitude": 30,
            "description": "Red truck near warehouse",
            "object": "truck"
        }

    ]

    return drone_events


def save_drone_data():

    data = generate_drone_data()

    os.makedirs("data", exist_ok=True)

    with open("data/drone_events.json", "w") as file:
        json.dump(data, file, indent=4)

    print("Drone data generated successfully!")

    print("\nTotal frames:", len(data))

    for event in data:
        print(
            f"Frame {event['frame_id']}: "
            f"{event['description']} "
            f"at {event['timestamp']}"
        )


if __name__ == "__main__":
    save_drone_data()
    

