# Smart Attendance System (Face Recognition)

A real-time attendance system that uses face recognition to automatically detect and log attendance via webcam, replacing manual roll-call with computer vision.

## Overview

The system captures a live video feed, detects faces, matches them against a set of known/enrolled faces, and logs attendance to a MySQL database — with a live web dashboard to view the feed and daily report.

## Screenshots

**Live face recognition feed:**
![Live Feed](screenshots/live_feed.png)

**Daily attendance report:**
![Attendance Report](screenshots/attendance_report.png)

## Tech Stack

- **Python** — core logic
- **OpenCV** — video capture and frame processing
- **face_recognition** (dlib-based) — face detection and encoding
- **Flask** — web server and live video streaming
- **MySQL** — attendance data storage
- **python-dotenv** — environment-based configuration

## How It Works

1. On startup, the app loads known faces from the `known_faces/` folder and generates face encodings for each person.
2. The webcam feed is streamed frame-by-frame through Flask.
3. Each frame is scanned for faces; detected faces are compared against known encodings using face distance matching.
4. A recognized face is marked present once per session and logged to MySQL with name, date, and time.
5. A `/report` route displays the day's attendance log; `/clear` resets the current session.

## Project Structure

```
smart_attendance_system/
├── app.py              # Flask app, video streaming, attendance logic
├── face_utils.py       # Face loading and recognition functions
├── database.py          # MySQL connection and schema setup
├── known_faces/         # Enrolled face images (not tracked in git)
├── static/               # CSS/JS assets
├── templates/            # HTML templates (index, report)
├── requirements.txt
├── .env.example
└── .gitignore
```

## Setup & Run

1. Clone the repo and install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Set up MySQL and create a database (e.g. `attendance_db`).
3. Copy `.env.example` to `.env` and fill in your own MySQL credentials:
   ```bash
   cp .env.example .env
   ```
4. Add face images of people to enroll into the `known_faces/` folder (filename = person's name, e.g. `john_doe.jpg`).
5. Run the app:
   ```bash
   python app.py
   ```
6. Open `http://localhost:5000` in your browser to view the live feed. Visit `/report` for the day's attendance log.

## Notes

- Face matching uses a distance threshold of `0.5` for balancing accuracy vs false positives — tune this in `face_utils.py` depending on lighting/camera quality.
- Attendance is deduplicated per session (a person is marked present only once per run).
