
import streamlit as st
import pandas as pd

from src.database import (
    create_tables,
    save_events,
    get_all_frames,
    get_all_alerts
)

from src.simulator import generate_drone_data
from src.detector import detect_objects
from src.alerts import generate_alerts



st.set_page_config(
    page_title="Drone Security Analyst",
    page_icon="🚁",
    layout="wide"
)



st.title("🚁 Drone Security Analyst")
st.caption("AI-powered Property Monitoring System")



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

    st.sidebar.success("Drone data processed!")
    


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

frames_df = pd.DataFrame(
    frames,
    columns=frame_columns
)

alerts_df = pd.DataFrame(
    alerts,
    columns=alert_columns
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
    "Count": [
        total_trucks,
        total_cars,
        total_people
    ]
})

st.bar_chart(
    object_counts.set_index("Object")
)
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
    ["All"] + sorted(frames_df["Location"].dropna().unique().tolist())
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