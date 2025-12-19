🧍‍♂️ People Detection & Unique Counting System
<p align="center"> <em>Fast • Accurate • FPS-Optimized • Clean UI</em> </p> <p align="center"> <img src="https://img.shields.io/badge/YOLOv8-Ultralytics-blue?style=for-the-badge"/> <img src="https://img.shields.io/badge/Streamlit-UI-red?style=for-the-badge"/> <img src="https://img.shields.io/badge/OpenCV-Video-green?style=for-the-badge"/> <img src="https://img.shields.io/badge/Python-3.10-yellow?style=for-the-badge"/> </p>
✨ Project Overview

This project is a People Detection & Unique Counting System that detects people in videos, tracks them across frames, and counts each person only once, even if they appear multiple times.

It is optimized for speed, uses FPS-based frame processing, and provides a clean Streamlit interface.

🎯 Key Highlights

✅ Real-time people detection
✅ Unique ID-based tracking (no duplicate counting)
✅ FPS-based fast processing
✅ Session-only frame storage
✅ Auto cleanup on new upload
✅ Clean & modern UI

🧠 How It Works (Visual Flow)
Upload Video
     ↓
FPS-based Frame Extraction
     ↓
YOLO Person Detection
     ↓
ID-based Tracking
     ↓
Unique People Counting
     ↓
Result Display (UI + Frames)

⚙️ Core Logic Explained (Simple)

The video is processed 1 frame per second (FPS optimization)

YOLO detects people in each selected frame

Tracker assigns a unique ID to each person

IDs are stored in a set to avoid duplicate counting

Detection frames are stored temporarily

Uploading a new video clears all old data automatically

🛠 Tech Stack
Component	Technology
Model	YOLOv8 (Ultralytics)
UI	Streamlit
Video	OpenCV
Language	Python 3.10
Tracking	ByteTrack (YOLO built-in)
📂 Project Structure
people_detection/
│
├── app.py          # Main Streamlit app
├── best.pt         # Trained YOLO model
├── upload/         # Temporary detection frames (auto-cleared)
├── README.md       # Documentation
└── .gitignore

▶️ How to Run
1️⃣ Install Dependencies
pip install streamlit ultralytics opencv-python numpy

2️⃣ Place Model
best.pt

3️⃣ Start Application
streamlit run app.py

🖥 UI Preview (Concept)

Upload video from sidebar

Click Start Processing

View:

Live detection frames

Unique people count

Stored frames (current session only)

(Old frames disappear automatically on new upload)

⚡ Performance Optimization

🚀 Processes only required frames

🧠 Avoids redundant detections

💾 No permanent storage of frames

🧹 Session-clean architecture

🎓 Use Cases

Crowd analysis

Classroom monitoring

Surveillance systems

Event crowd counting

Smart city solutions

🏁 Conclusion

This system provides an efficient and reliable solution for detecting and counting people in videos while maintaining high performance and a clean user experience. It is suitable for both academic projects and real-world applications.

👤 Author

Mustafeez Shaikh
BE – Computer Science Engineering

<p align="center"> ⭐ If you like this project, give it a star! </p>