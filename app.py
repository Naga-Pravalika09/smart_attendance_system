from flask import Flask, render_template, Response, redirect, jsonify
from database import get_db, init_db
from face_utils import load_known_faces, recognize_faces
import cv2
from datetime import date, datetime

app = Flask(__name__)
init_db()

# Load known faces on startup
known_encodings, known_names = load_known_faces()
marked_today = set()

def mark_attendance(name):
    if name == "Unknown" or name in marked_today:
        return
    marked_today.add(name)
    try:
        conn = get_db()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO attendance (student_name, date, time) VALUES (%s, %s, %s)",
            (name, date.today(), datetime.now().strftime("%H:%M:%S")))
        conn.commit()
        conn.close()
        print(f"Attendance marked: {name}")
    except Exception as e:
        print(f"Error marking attendance: {e}")

def generate_frames():
    camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    if not camera.isOpened():
        print("Error: Camera not accessible")
        return

    frame_count = 0
    last_names = []

    while True:
        success, frame = camera.read()
        if not success:
            break

        frame_count += 1

        # Only run the expensive face recognition every 5th frame
        if frame_count % 5 == 0:
            last_names = recognize_faces(frame, known_encodings, known_names)
            for name in last_names:
                mark_attendance(name)

        # Draw the most recent recognition result on every frame
        for name in last_names:
            color = (0, 200, 0) if name != "Unknown" else (0, 0, 200)
            cv2.putText(frame, name, (30, 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)

        # encode frame for streaming
        ret, buffer = cv2.imencode('.jpg', frame)
        if not ret:
            continue
        frame_bytes = buffer.tobytes()
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' +
               frame_bytes + b'\r\n')

    camera.release()

@app.route("/")
def index():
    today_count = len(marked_today)
    return render_template("index.html",
                           total_faces=len(known_names),
                           today_count=today_count,
                           known_names=known_names)

@app.route("/video_feed")
def video_feed():
    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route("/report")
def report():
    conn = get_db()
    cur = conn.cursor(dictionary=True)
    cur.execute(
        "SELECT * FROM attendance WHERE date=%s ORDER BY time DESC",
        (date.today(),))
    records = cur.fetchall()
    conn.close()
    return render_template("report.html",
                           records=records,
                           today=str(date.today()),
                           count=len(records))

@app.route("/clear")
def clear():
    marked_today.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)