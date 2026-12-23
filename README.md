
# Drone Security Analyst – Agentic AI Prototype

## Project Overview

The Drone Security Analyst is a prototype developed for the FlytBase Agentic AI Engineer Hiring Assignment.

It demonstrates how simulated drone telemetry and sample aerial images can be processed to identify objects, generate security alerts, and present monitoring information through an interactive dashboard.

## Key Features

- YOLO-based image object detection.
- Detection of people, cars, and trucks.
- Model confidence scores for detected objects.
- Simulated drone telemetry and event generation.
- Automated security alert generation.
- SQLite database for storing drone events and alerts.
- CSV export of YOLO detection results.
- Interactive Streamlit monitoring dashboard.
- Search and filtering of drone events.
- Drone image gallery with detection details.
- Object detection statistics and event summaries.

## Technologies Used

- Python
- YOLO (Ultralytics)
- Streamlit
- Pandas
- SQLite
- Pillow

## Project Structure

```text
FlytBase_Drone_Security_Agent/
│
├── data/
│   ├── drone_events.json
│   ├── drone_security.db
│   └── yolo_detection_results.csv
│
├── frames/
│   ├── frame_1.jpg
│   ├── frame_2.jpg
│   ├── frame_3.jpg
│   ├── frame_4.jpg
│   └── frame_5.jpg
│
├── src/
│   ├── __init__.py
│   ├── simulator.py
│   ├── detector.py
│   ├── vision_detector.py
│   ├── alerts.py
│   ├── database.py
│   └── image_loader.py
│
├── app.py
├── app_backup.py
├── requirements.txt
├── README.md
└── .gitignore
```

## How to Run the Project

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd FlytBase_Drone_Security_Agent
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Environment

Windows PowerShell:

```bash
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run YOLO Image Detection

```bash
python -m src.vision_detector
```

This processes the sample images and saves the results in:

`data/yolo_detection_results.csv`

The first run may download the pretrained YOLO weights.

### 6. Launch the Dashboard

```bash
streamlit run app.py
```

Open `http://localhost:8501` in your browser.

## System Workflow

1. Load simulated drone images and telemetry.
2. Process images using the pretrained YOLO model.
3. Identify supported objects such as people, cars, and trucks.
4. Extract detection confidence scores.
5. Save image detection results to CSV.
6. Generate simulated security events and alerts.
7. Store event records and alerts in SQLite.
8. Display monitoring information through Streamlit.

## Current Limitations

- Uses five simulated sample images rather than live drone footage.
- Uses a pretrained YOLO model.
- Object detection may include duplicate or incorrect detections.
- Confidence scores do not guarantee correct identification.
- Security alerts require human review.
- Live drone integration is not implemented.

## Future Improvements

- Live drone video integration.
- Improved object detection and duplicate filtering.
- Real-time event processing.
- Advanced searchable image indexing.
- AI-generated video summaries.
- Interactive monitoring and alert management.

## Project Note

This is an educational prototype demonstrating image-based object detection, simulated drone event processing, and security monitoring. It is not a production-ready security system.
