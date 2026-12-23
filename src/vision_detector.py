

from ultralytics import YOLO
import os
import pandas as pd

model = YOLO("yolov8n.pt")

FRAME_FOLDER = "frames"

TARGET_OBJECTS = ["person", "car", "truck"]


def detect_objects_in_images():

    detection_records = []

    print("\nYOLO IMAGE DETECTION RESULTS\n")

    for filename in sorted(os.listdir(FRAME_FOLDER)):

        if filename.lower().endswith((".jpg", ".jpeg", ".png")):

            image_path = os.path.join(FRAME_FOLDER, filename)

            results = model(image_path, verbose=False)

            print("Image:", filename)

            for result in results:

                for box in result.boxes:

                    class_id = int(box.cls[0])
                    object_name = model.names[class_id]
                    confidence = float(box.conf[0])

                    if object_name in TARGET_OBJECTS:

                        detection_records.append({
                            "Image": filename,
                            "Object": object_name,
                            "Confidence": round(confidence, 4)
                        })

                        print(
                            "Detected:", object_name,
                            "| Confidence:", round(confidence, 2)
                        )

            print("-" * 40)

    df = pd.DataFrame(
        detection_records,
        columns=["Image", "Object", "Confidence"]
    )

    os.makedirs("data", exist_ok=True)

    df.to_csv(
        "data/yolo_detection_results.csv",
        index=False
    )

    print("\nDetection results saved successfully!")
    print("File: data/yolo_detection_results.csv")


if __name__ == "__main__":
    detect_objects_in_images()
