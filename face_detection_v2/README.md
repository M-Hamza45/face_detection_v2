# 🎯 Face Detection Dashboard
### Human Face Detection using OpenCV — No API Key Required

---

## 📁 Project Structure

```
face_detection_project/
│
├── app.py                  ← Main Flask application
├── requirements.txt        ← Python dependencies
├── faces.csv               ← Dataset (bounding box annotations)
├── templates/
│   └── index.html          ← Dashboard UI
├── images/                 ← 2204 face images (JPG)
└── static/
    └── detected/           ← Output folder
```

---

## ⚙️ Step-by-Step Setup (Run Karne ka Tarika)

### Step 1 — Python Check karo
```bash
python --version
# Python 3.8 ya usse upar hona chahiye
```

### Step 2 — Project folder mein jao
```bash
cd face_detection_project
```

### Step 3 — Virtual Environment banao (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 4 — Dependencies install karo
```bash
pip install -r requirements.txt
```

### Step 5 — App chalao
```bash
python app.py
```

### Step 6 — Browser mein open karo
```
http://127.0.0.1:5000
```

---

## 🖥️ Dashboard Features

| Tab        | Kaam                                                      |
|------------|-----------------------------------------------------------|
| 📊 Overview | Dataset statistics, image count, annotation info          |
| 🔍 Detect   | Ek image select karo, face detection chalao               |
| ⚡ Batch    | Multiple images ek saath process karo                     |

---

## 🎛️ Detection Settings

- **Scale Factor** — 1.05 se 1.5 tak (chota = zyada sensitive)
- **Min Neighbors** — 1 se 10 tak (bara = sirf strong detections)
- **Ground Truth** — Dataset ke original boxes bhi dikhao (blue)

---

## 🟢 Color Code

| Color  | Matlab                       |
|--------|------------------------------|
| 🟢 Green | Detected Face (OpenCV)       |
| 🔵 Blue  | Ground Truth (faces.csv)     |

---

## ❓ Common Issues

**Port busy error?**
```bash
python app.py --port 5001
# ya app.py mein port=5000 ko 5001 kar do
```

**OpenCV install nahi ho raha?**
```bash
pip install opencv-python-headless
```

**Images nahi dikh rahi?**
- `images/` folder `app.py` ke saath same directory mein hona chahiye
- `faces.csv` bhi same folder mein hona chahiye

---

## 🛠️ Tech Stack

- **Backend**: Python + Flask
- **Face Detection**: OpenCV Haar Cascades (bilkul free, no API)
- **Frontend**: Pure HTML + CSS + JavaScript
- **Dataset**: 2204 images + faces.csv annotations

---

*Koi bhi API key ya internet connection required nahi hai detection ke liye!*
