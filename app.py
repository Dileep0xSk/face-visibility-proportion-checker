import os
import cv2
import numpy as np
import time
from flask import Flask, request, jsonify

app = Flask(__name__)

# -----------------------------
# Upload folder
# -----------------------------
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


# -----------------------------
# Face check logic
# -----------------------------
def check_face_from_image(image):
    if image is None:
        return False, "Uploaded file is not a supported image (video files are not allowed)"

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.3,
        minNeighbors=5
    )

    if len(faces) == 0:
        return False, "No face detected"

    if len(faces) > 1:
        return False, "Multiple faces detected"

    x, y, w, h = faces[0]
    img_h, img_w, _ = image.shape

    face_area = w * h
    image_area = img_w * img_h

    if face_area < 0.20 * image_area:
        return False, "Face too small or too far"

    face_center_x = x + w / 2
    face_center_y = y + h / 2

    img_center_x = img_w / 2
    img_center_y = img_h / 2

    if abs(face_center_x - img_center_x) > img_w * 0.2 or \
       abs(face_center_y - img_center_y) > img_h * 0.2:
        return False, "Face not centered properly"

    return True, "Face is proper and clearly visible"


# -----------------------------
# Routes
# -----------------------------
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "status": "running",
        "message": "Face Visibility & Proportion Checker API is running"
    })


@app.route("/upload", methods=["POST"])
def upload_image():
    if "image" not in request.files:
        return jsonify({
            "status": "failed",
            "result": "No file uploaded"
        }), 400

    file = request.files["image"]

    if file.filename == "":
        return jsonify({
            "status": "failed",
            "result": "Empty file name"
        }), 400

    # Read raw bytes
    file_bytes = file.read()

    if len(file_bytes) == 0:
        return jsonify({
            "status": "failed",
            "result": "Empty or corrupted file"
        }), 400

    # Decode image
    image = cv2.imdecode(
        np.frombuffer(file_bytes, np.uint8),
        cv2.IMREAD_COLOR
    )

    valid, message = check_face_from_image(image)

    # ✅ SAVE IMAGE ONLY IF VALID
    saved_path = None
    if valid:
        filename = f"{int(time.time())}.jpg"
        saved_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
        cv2.imwrite(saved_path, image)

    return jsonify({
        "status": "success" if valid else "failed",
        "result": message,
        "saved": valid,
        "file_path": saved_path if valid else None
    })


# -----------------------------
# Server start
# -----------------------------
if __name__ == "__main__":
    print("🚀 Server started at http://127.0.0.1:5000")
    app.run(host="0.0.0.0", port=5000, debug=True)
