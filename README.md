# 🧍 People Detection & Unique Counting System

This project is a **People Detection and Unique Counting System** that detects people in videos, tracks them across frames, and counts **each person only once**, even if the same person appears multiple times in the video.

The system is designed to be **fast**, **clean**, and **easy to use**, with a simple Streamlit-based user interface.

---

## 📌 Features

- Detects people in video input
- Tracks people using unique IDs
- Prevents duplicate counting of the same person
- FPS-based frame processing for faster execution
- Clean and simple Streamlit UI
- Session-based results (old data is cleared automatically)

---


## 🧠 How the System Works

1. A video is uploaded by the user.
2. The video is processed at fixed FPS intervals to reduce computation.
3. YOLO detects people in the selected frames.
4. A tracker assigns a unique ID to each person.
5. Unique IDs are stored to avoid counting the same person again.
6. Detection frames are displayed only for the current video.
7. When a new video is uploaded, all previous results are cleared.

---

## 🛠 Technologies Used

- Python 3.10  
- YOLOv8 (Ultralytics)  
- OpenCV  
- Streamlit  
- NumPy  

---

## 📂 Project Structure

Simple_People_detection_System/
│
├── app.py # Main Streamlit application
├── best.pt # Trained YOLO model
├── upload/ # Temporary detection frames (auto-cleared)
├── README.md # Project documentation
└── .gitignore

yaml
Copy code

---

## ▶️ How to Run the Project

### Step 1: Install Dependencies
```bash
pip install streamlit ultralytics opencv-python numpy
Step 2: Add the Model
Place the trained YOLO model file in the project folder:

Copy code
best.pt
Step 3: Run the Application
bash
Copy code
streamlit run app.py
🖥 How to Use the Application
Upload an MP4 video file.

Click Start Processing.

The system will:

Detect people in the video

Track each person using unique IDs

Display the unique people count

Show selected detection frames

Old frames and results are automatically removed when a new video is uploaded.

⚡ Performance Optimization
Processes only selected frames instead of every frame

Reduces processing time significantly

Avoids redundant detections

Suitable for low-resource systems

🎯 Use Cases
Crowd analysis

Classroom monitoring

Surveillance systems

Event crowd counting

Smart city applications

📌 Conclusion
This project provides a reliable and efficient solution for detecting and counting people in videos without duplicate counting.
It combines deep learning with tracking to achieve accurate results while maintaining fast performance and a clean user experience.

👤 Author
Mustafeez Shaikh
BE – Computer Science Engineering
