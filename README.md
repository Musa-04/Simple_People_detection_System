🧍 People Detection & Unique Counting System

This project is a real-time People Detection and Unique Counting System built using YOLO (Ultralytics) and Streamlit.
It detects people in a video, tracks them across frames, and counts unique individuals without duplicate counting.

🚀 Key Features

✅ Detects people in videos

🎯 Tracks each person using unique IDs

👥 Counts unique people (no repeated counting)

⚡ Fast processing using FPS-based frame skipping

🖼 Stores detection frames only for the current video

🧹 Automatically clears old data when a new video is uploaded

🎨 Clean and simple Streamlit UI

🧠 How It Works (Simple Logic)

User uploads a video.

Video is processed frame-by-frame (1 frame per second for speed).

YOLO detects people and assigns tracking IDs.

Same person appearing in multiple frames keeps the same ID.

Unique IDs are stored to avoid duplicate counting.

Detection frames are saved temporarily and shown in UI.

When a new video is uploaded, all previous frames are cleared.

🛠 Technologies Used

Python 3.10

YOLOv8 (Ultralytics)

OpenCV

Streamlit

NumPy

📂 Project Structure
people_detection/
│
├── app.py                # Main Streamlit application
├── best.pt               # Trained YOLO model (people detection)
├── upload/               # Temporary stored frames (auto cleared)
├── README.md             # Project documentation

▶️ How to Run the Project
1️⃣ Install Requirements
pip install streamlit ultralytics opencv-python numpy

2️⃣ Place Model

Put your trained YOLO model here:

best.pt

3️⃣ Run Application
streamlit run app.py

4️⃣ Use the App

Upload an MP4 video

Click Start Processing

View detected people and unique count

⚡ Performance Optimization

Uses FPS-based frame skipping (1 frame per second)

Avoids processing unnecessary frames

Reduces CPU/GPU load significantly

🧪 Example Output

Bounding boxes with person ID + confidence

Unique people count displayed in real time

Selected detection frames shown in UI

🎓 Use Cases

Crowd analysis

Classroom monitoring

Surveillance systems

Smart city applications

Event crowd counting

📌 Conclusion

This system provides an efficient and accurate way to detect and count people in videos without duplication.
It is lightweight, fast, and easy to use, making it suitable for academic and real-world applications.

👤 Author

Mustafeez Shaikh
BE – Computer Science Engineering
