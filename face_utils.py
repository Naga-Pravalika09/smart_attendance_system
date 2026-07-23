import face_recognition
import os
import numpy as np

def load_known_faces(folder="known_faces"):
    known_encodings = []
    known_names = []

    if not os.path.exists(folder):
        os.makedirs(folder)
        print(f"Created folder: {folder}")
        return known_encodings, known_names

    for filename in os.listdir(folder):
        if filename.lower().endswith((".jpg", ".jpeg", ".png")):
            path = os.path.join(folder, filename)
            try:
                image = face_recognition.load_image_file(path)
                encodings = face_recognition.face_encodings(image)
                if encodings:
                    known_encodings.append(encodings[0])
                    name = os.path.splitext(filename)[0]
                    known_names.append(name)
                    print(f"Loaded face: {name}")
                else:
                    print(f"No face found in {filename} — skipping")
            except Exception as e:
                print(f"Error loading {filename}: {e}")

    print(f"Total faces loaded: {len(known_names)}")
    return known_encodings, known_names

def recognize_faces(frame, known_encodings, known_names):
    # resize for faster processing
    small_frame = frame[::2, ::2]
    rgb_frame = np.ascontiguousarray(small_frame[:, :, ::-1])
    face_locations = face_recognition.face_locations(rgb_frame)
    face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)

    detected_names = []
    for encoding in face_encodings:
        name = "Unknown"
        if known_encodings:
            distances = face_recognition.face_distance(known_encodings, encoding)
            best_match = np.argmin(distances)
            if distances[best_match] < 0.5:
                name = known_names[best_match]
        detected_names.append(name)

    return detected_names