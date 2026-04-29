import os, base64, cv2, numpy as np
from flask import Flask, render_template, request, jsonify
from pathlib import Path

app = Flask(__name__)

BASE_DIR = Path(__file__).parent
IMAGES_DIR = BASE_DIR / "images"
IMAGES_DIR.mkdir(exist_ok=True)

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

# ───────── STATS ─────────
def get_stats():
    images = [f for f in os.listdir(IMAGES_DIR)
              if f.lower().endswith((".jpg",".png",".jpeg",".webp"))]

    return {
        "total_images": len(images),
        "images_list": images,
        "model_loaded": True
    }

# ───────── BASE64 ─────────
def img_to_base64(img):
    _, buf = cv2.imencode(".jpg", img)
    return base64.b64encode(buf).decode()

# ───────── DETECT (ALWAYS FRESH) ─────────
def detect_faces(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30,30)
    )

    return faces

# ───────── DRAW BOXES ─────────
def draw_faces(img, faces):
    for i, (x, y, w, h) in enumerate(faces):
        cv2.rectangle(img, (x,y), (x+w,y+h), (0,255,0), 2)
        cv2.putText(img, f"Face {i+1}",
                    (x, y-8),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (0,255,0), 2)

    # top label
    cv2.rectangle(img, (0,0), (img.shape[1], 40), (0,0,0), -1)
    cv2.putText(img, f"Faces Detected: {len(faces)}",
                (10, 28),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0,255,255), 2)

    return img

# ───────── HOME ─────────
@app.route("/")
def index():
    return render_template("index.html", stats=get_stats())

# ───────── UPLOAD (EVERY TIME NEW RESULT) ─────────
@app.route("/api/upload", methods=["POST"])
def upload():
    file = request.files["file"]

    img_bytes = np.frombuffer(file.read(), np.uint8)
    img = cv2.imdecode(img_bytes, cv2.IMREAD_COLOR)

    if img is None:
        return jsonify({"error": "Invalid image"})

    # SAVE every upload (overwrite safe)
    save_path = IMAGES_DIR / file.filename
    cv2.imwrite(str(save_path), img)

    # 🔥 ALWAYS fresh detection
    faces = detect_faces(img.copy())
    result_img = draw_faces(img.copy(), faces)

    return jsonify({
        "faces_found": int(len(faces)),
        "image_b64": img_to_base64(result_img),
        "status": "processed fresh"
    })

# ───────── DATASET DETECT ─────────
@app.route("/api/detect", methods=["POST"])
def detect():
    data = request.json
    filename = data["filename"]

    img = cv2.imread(str(IMAGES_DIR / filename))

    if img is None:
        return jsonify({"error": "Image not found"})

    faces = detect_faces(img.copy())
    result_img = draw_faces(img.copy(), faces)

    return jsonify({
        "filename": filename,
        "faces_found": int(len(faces)),
        "image_b64": img_to_base64(result_img)
    })

# ───────── RUN ─────────
if __name__ == "__main__":
    print("Face Detection Running: http://127.0.0.1:5000")
    app.run(debug=True)