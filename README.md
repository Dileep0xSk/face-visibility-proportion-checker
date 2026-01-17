# 🧠 Automated Face Visibility & Proportion Checker

A **Python + Flask API** that validates uploaded images by checking whether a **single human face is clearly visible, properly centered, and proportionally sized**.
Only **valid images are saved locally**.

This project is ideal for:

* Profile photo validation
* KYC / onboarding systems
* Passport-style photo checks
* Any application requiring face quality validation

---

## ✨ Features

* ✅ Accepts **all common image formats** (JPG, PNG, WEBP, BMP, etc.)
* 🚫 Automatically rejects **videos and unsupported files**
* 👤 Detects **exactly one face**
* 📐 Validates **face size (proportion)**
* 🎯 Checks **face centering**
* 💾 Saves image **only if validation passes**
* ⚡ Fast and lightweight (OpenCV Haar Cascade)
* 🔌 Easy to integrate with frontend or mobile apps

---

## 🛠 Tech Stack

* Python 3.8+
* Flask
* OpenCV
* NumPy

---

## 📁 Project Structure

```
automated-face-visibility-proportion-checker/
│
├── app.py              # Main Flask application
├── uploads/            # Saved valid images (auto-created)
├── requirements.txt    # Dependencies
└── README.md           # Project documentation
```

---

## 📦 Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/automated-face-visibility-proportion-checker.git
cd automated-face-visibility-proportion-checker
```

### 2️⃣ Create virtual environment (optional but recommended)

```bash
python -m venv venv
venv\Scripts\activate    # Windows
# source venv/bin/activate  # Linux/Mac
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🚀 Run the Server

```bash
python app.py
```

Server will start at:

```
http://127.0.0.1:5000
```

---

## 🔍 API Endpoints

### ✅ Health Check

**GET** `/`

**Response**

```json
{
  "status": "running",
  "message": "Face Visibility & Proportion Checker API is running"
}
```

---

### 📤 Upload Image for Validation

**POST** `/upload`

#### Request (form-data)

| Key   | Type | Description                       |
| ----- | ---- | --------------------------------- |
| image | File | Image file (JPG, PNG, WEBP, etc.) |

#### Example (Postman)

* Method: `POST`
* Body → `form-data`
* Key: `image`
* Type: `File`

---

## 📥 Response Examples

### ✔ Valid Image (Saved Locally)

```json
{
  "status": "success",
  "result": "Face is proper and clearly visible",
  "saved": true,
  "file_path": "uploads/1737028452.jpg"
}
```

### ❌ Invalid Image

```json
{
  "status": "failed",
  "result": "Face not centered properly",
  "saved": false,
  "file_path": null
}
```

### ❌ Unsupported File (Video)

```json
{
  "status": "failed",
  "result": "Uploaded file is not a supported image (video files are not allowed)"
}
```

---

## 🧪 Validation Rules

An image is considered **valid** only if:

* Exactly **one face** is detected
* Face covers **at least 20%** of image area
* Face is **centered** (not cropped or off-frame)
* Image is a **static image** (not a video)

---

## 💾 Image Saving Logic

* Images are saved **only when validation passes**
* Saved in the `uploads/` folder
* Filename format: `timestamp.jpg`
* Invalid images are **never saved**

---

## 🚫 Not Supported

* Video files (`.mp4`, `.avi`, `.mov`, etc.)
* Group photos
* Side-face or extremely blurred images

---

## 🔒 Production Notes

* Use behind **NGINX / Gunicorn** for production
* Add authentication if exposed publicly
* Consider rate-limiting for security
* Haar Cascade is fast but not perfect (see improvements below)

---

## 🚀 Possible Improvements

* Blur detection
* Lighting / exposure checks
* Face angle detection
* Video frame support
* Deep learning models (MediaPipe / DeepFace)
* Frontend upload UI
* Cloud storage (AWS S3, GCP)

---

## 👨‍💻 Author

Built with ❤️ for real-world image validation use cases.

---

## 📜 License

MIT License – free to use, modify, and distribute.