

import streamlit as st
import pandas as pd
import os
from src.database import (
    create_tables,
    save_events,
    get_all_frames,
    get_all_alerts
)

from src.simulator import generate_drone_data
from src.detector import detect_objects
from src.alerts import generate_alerts

YOLO_CSV_PATH = "data/yolo_detection_results.csv"

if os.path.exists(YOLO_CSV_PATH):
    yolo_df = pd.read_csv(YOLO_CSV_PATH)
else:
    yolo_df = pd.DataFrame(
        columns=["Image", "Object", "Confidence"]
    )

st.set_page_config(
    page_title="Drone Security Analyst",
    page_icon="🚁",
    layout="wide"
)

st.title("🚁 Drone Security Analyst")
st.caption("Simulated Drone Monitoring and Security Analysis System")

create_tables()


def process_drone_data():
    events = generate_drone_data()
    detected_events = detect_objects(events)
    security_alerts = generate_alerts(detected_events)

    import sqlite3

    connection = sqlite3.connect("data/drone_security.db")
    connection.execute("DELETE FROM alerts")
    connection.commit()
    connection.close()

    save_events(detected_events, security_alerts)


st.sidebar.header("Drone Controls")

if st.sidebar.button("Process Drone Data"):
    process_drone_data()
    st.sidebar.success("Drone data processed successfully!")


frames = get_all_frames()
alerts = get_all_alerts()

frame_columns = [
    "Frame ID",
    "Timestamp",
    "Location",
    "Altitude",
    "Description",
    "Detected Objects"
]

alert_columns = [
    "Alert ID",
    "Frame ID",
    "Timestamp",
    "Location",
    "Alert Type",
    "Severity",
    "Message"
]

frames_df = pd.DataFrame(frames, columns=frame_columns)
alerts_df = pd.DataFrame(alerts, columns=alert_columns)



simulated_events = generate_drone_data()
confidence_events = detect_objects(simulated_events)

confidence_map = {}

for event in confidence_events:
    confidence_text = ", ".join(
        f"{item['object']}: {item['confidence']:.0%}"
        for item in event["detected_objects"]
    )
    confidence_map[event["frame_id"]] = confidence_text

if not frames_df.empty:
    frames_df["Detection Confidence"] = (
        frames_df["Frame ID"].map(confidence_map)
    )



st.header("📊 Monitoring Overview")

col1, col2, col3, col4 = st.columns(4)

total_frames = len(frames_df)

if total_frames > 0:
    all_objects = frames_df["Detected Objects"].fillna("")

    total_trucks = sum(
        "truck" in objects.split(", ")
        for objects in all_objects
    )

    total_cars = sum(
        "car" in objects.split(", ")
        for objects in all_objects
    )

    total_people = sum(
        "person" in objects.split(", ")
        for objects in all_objects
    )
else:
    total_trucks = 0
    total_cars = 0
    total_people = 0

col1.metric("Total Frames", total_frames)
col2.metric("Trucks", total_trucks)
col3.metric("Cars", total_cars)
col4.metric("People", total_people)



st.header("📝 Automated Event Summary")

if total_frames > 0:
    summary = (
        f"The drone processed {total_frames} frames and detected "
        f"{total_trucks} trucks, {total_cars} cars, and "
        f"{total_people} people. "
        f"A total of {len(alerts_df)} security alerts were generated."
    )
    st.info(summary)
else:
    st.info("No drone observations are available yet.")



st.header("📈 Object Detection Statistics")

object_counts = pd.DataFrame({
    "Object": ["Truck", "Car", "Person"],
    "Count": [total_trucks, total_cars, total_people]
})

st.bar_chart(object_counts.set_index("Object"))



st.header("📋 Detection Logs")

if not frames_df.empty:
    st.dataframe(
        frames_df,
        use_container_width=True,
        hide_index=True
    )
else:
    st.info("No frame records available.")



st.header("🚨 Security Alerts")

if not alerts_df.empty:
    st.dataframe(
        alerts_df,
        use_container_width=True,
        hide_index=True
    )
else:
    st.success("No security alerts recorded.")



st.header("🔍 Search Drone Events")

search_options = ["All", "truck", "car", "person"]

selected_object = st.selectbox(
    "Select an object",
    search_options
)

selected_location = st.selectbox(
    "Select location",
    ["All"] + sorted(
        frames_df["Location"].dropna().unique().tolist()
    )
)

search_time = st.text_input(
    "Search by time (e.g. 10:00 or 00:01)"
)

search_results = frames_df.copy()

if selected_object != "All":
    search_results = search_results[
        search_results["Detected Objects"].fillna("").apply(
            lambda value: selected_object in value.split(", ")
        )
    ]

if selected_location != "All":
    search_results = search_results[
        search_results["Location"] == selected_location
    ]

if search_time:
    search_results = search_results[
        search_results["Timestamp"].str.contains(
            search_time,
            case=False,
            na=False
        )
    ]

st.dataframe(
    search_results,
    use_container_width=True,
    hide_index=True
)


# Drone telemetry
st.header("📡 Drone Telemetry")

if not frames_df.empty:
    st.dataframe(
        frames_df[
            ["Frame ID", "Timestamp", "Location", "Altitude"]
        ],
        use_container_width=True,
        hide_index=True
    )


st.divider()

st.caption(
    "FlytBase Agentic AI Assignment | Drone Security Analyst Prototype"
)

st.caption(
    "Note: Object detection uses simulated text rules. "
    "Confidence scores are illustrative, not trained AI predictions."
)

# Actual YOLO Image Detection Results
st.header("🤖 YOLO Image Detection Results")

if not yolo_df.empty:

    st.metric(
        "Total YOLO Detections",
        len(yolo_df)
    )

    display_yolo_df = yolo_df.copy()

    display_yolo_df["Confidence"] = (
        display_yolo_df["Confidence"] * 100
    ).round(2).astype(str) + "%"

    st.dataframe(
        display_yolo_df,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("YOLO Object Detection Summary")

    yolo_counts = (
        yolo_df["Object"]
        .value_counts()
        .reset_index()
    )

    yolo_counts.columns = ["Object", "Count"]

    st.bar_chart(
        yolo_counts.set_index("Object")
    )

else:
    st.info("No YOLO image detection results available.")
if not yolo_df.empty:

    csv_data = yolo_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="📥 Download YOLO Detection Results",
        data=csv_data,
        file_name="yolo_detection_results.csv",
        mime="text/csv"
    )

st.header("📸 Drone Image Gallery")

frame_folder = "frames"

if os.path.exists(frame_folder):

    image_files = sorted([
        file for file in os.listdir(frame_folder)
        if file.lower().endswith((".jpg", ".jpeg", ".png"))
    ])

    if image_files:

        columns = st.columns(2)

        for index, filename in enumerate(image_files):

            image_path = os.path.join(frame_folder, filename)

           

st.header("📸 Drone Image Gallery")

frame_folder = "frames"

if os.path.exists(frame_folder):

    image_files = sorted([
        file for file in os.listdir(frame_folder)
        if file.lower().endswith((".jpg", ".jpeg", ".png"))
    ])

    if image_files:

        columns = st.columns(2)

        for index, filename in enumerate(image_files):

            image_path = os.path.join(frame_folder, filename)

            image_detections = yolo_df[
                yolo_df["Image"] == filename
            ]

            with columns[index % 2]:

                st.image(
                    image_path,
                    caption=filename,
                    use_container_width=True
                )

                st.write("**Detected Objects:**")

                if not image_detections.empty:

                    for _, detection in image_detections.iterrows():

                        st.write(
                            f"- {detection['Object']} "
                            f"({detection['Confidence']:.1%})"
                        )

                else:
                    st.info("No target objects detected.")

    else:
        st.info("No drone images found.")

else:
    st.warning("Frames folder not found.")


st.header("⚠️ Project Limitations")

st.markdown("""
- The current demonstration uses five simulated sample images.
- YOLO uses a pretrained model for object detection.
- Detection results may include duplicate or incorrect detections.
- Confidence scores are model estimates, not guarantees.
- Security alerts require human review before any action.
- This prototype does not provide continuous live drone monitoring.
""")


st.header("🏗️ System Architecture")

st.markdown("""
1. **Drone Image Input:** Loads sample images from the frames folder.
2. **YOLO Detection:** Identifies people, cars, and trucks.
3. **Detection Storage:** Saves object detection results in CSV format.
4. **Event Simulation:** Generates simulated drone telemetry.
5. **Alert Generation:** Identifies events requiring security review.
6. **SQLite Database:** Stores frame records and security alerts.
7. **Streamlit Dashboard:** Displays images, detections, statistics, and alerts.
""")
