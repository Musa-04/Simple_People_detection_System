import streamlit as st
from ultralytics import YOLO
import cv2
import tempfile
import numpy as np
import time
import os
import shutil

# ==================================================
# CONFIG
# ==================================================
UPLOAD_DIR = "upload"
FRAME_SKIP_SECONDS = 1      # FAST: 1 frame per second
MAX_GALLERY_IMAGES = 6

os.makedirs(UPLOAD_DIR, exist_ok=True)

# ==================================================
# PAGE CONFIG
# ==================================================
st.set_page_config(
    page_title="People Detection & Tracking",
    page_icon="🧍",
    layout="wide"
)

# ==================================================
# SESSION INIT
# ==================================================
if "saved_frames" not in st.session_state:
    st.session_state.saved_frames = []

if "last_uploaded_name" not in st.session_state:
    st.session_state.last_uploaded_name = None

# ==================================================
# UI
# ==================================================
st.markdown("## 🧍 People Detection & Unique Counting System")
st.markdown("Fast FPS-based processing • Clean UI • Session-only frames")

with st.sidebar:
    st.markdown("### ⚙️ Controls")
    conf = st.slider("Confidence Threshold", 0.1, 1.0, 0.4, 0.05)
    uploaded_file = st.file_uploader("Upload Video", type=["mp4"])
    start = st.button("🚀 Start Processing")

# ==================================================
# LOAD MODEL
# ==================================================
@st.cache_resource
def load_model():
    return YOLO("best.pt")

model = load_model()

# ==================================================
# CLEAR OLD DATA ON NEW UPLOAD
# ==================================================
if uploaded_file is not None:
    if st.session_state.last_uploaded_name != uploaded_file.name:
        # New video detected → CLEAN EVERYTHING
        st.session_state.last_uploaded_name = uploaded_file.name
        st.session_state.saved_frames.clear()

        if os.path.exists(UPLOAD_DIR):
            shutil.rmtree(UPLOAD_DIR)
        os.makedirs(UPLOAD_DIR, exist_ok=True)

# ==================================================
# PROCESS VIDEO
# ==================================================
if start and uploaded_file:

    st.success("New video uploaded — previous data cleared")

    # Save video
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp4") as tmp:
        tmp.write(uploaded_file.read())
        video_path = tmp.name

    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        st.error("Could not open video")
        st.stop()

    fps = cap.get(cv2.CAP_PROP_FPS)
    skip_frames = int(fps * FRAME_SKIP_SECONDS)

    video_col, stats_col = st.columns([3, 1])
    frame_placeholder = video_col.empty()
    people_metric = stats_col.metric("👥 Unique People", 0)

    frame_no = 0
    unique_ids = set()
    start_time = time.time()

    print("\n=========== VIDEO INFO ===========")
    print(f"[INFO] FPS: {fps}")
    print(f"[INFO] Processing every {skip_frames} frames")
    print("=================================\n")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame_no += 1
        if frame_no % skip_frames != 0:
            continue

        timestamp = frame_no / fps

        results = model.track(
            source=frame,
            conf=conf,
            persist=True,
            verbose=False
        )

        boxes = results[0].boxes
        if boxes.id is not None:
            for tid in boxes.id.cpu().numpy():
                unique_ids.add(int(tid))

        print(
            f"[FRAME {frame_no} | {timestamp:.2f}s] "
            f"Unique People: {len(unique_ids)}"
        )

        people_metric.metric("👥 Unique People", len(unique_ids))

        annotated = results[0].plot()
        annotated_rgb = cv2.cvtColor(annotated, cv2.COLOR_BGR2RGB)
        frame_placeholder.image(annotated_rgb, channels="RGB")

        # Save frame
        fname = f"frame_{int(time.time())}.jpg"
        fpath = os.path.join(UPLOAD_DIR, fname)
        cv2.imwrite(fpath, annotated)
        st.session_state.saved_frames.append(fpath)

    cap.release()

    elapsed = time.time() - start_time

    print("\n========= FINAL RESULT =========")
    print(f"[RESULT] Unique People: {len(unique_ids)}")
    print(f"[TIME] {elapsed:.2f} seconds")
    print("================================\n")

    st.success(f"✅ Total Unique People Detected: {len(unique_ids)}")

# ==================================================
# GALLERY (ONLY CURRENT VIDEO)
# ==================================================
st.markdown("## 🖼️ Stored Detection Frames (Current Video)")

frames = st.session_state.saved_frames[-MAX_GALLERY_IMAGES:]

if frames:
    cols = st.columns(3)
    for i, img in enumerate(frames):
        with cols[i % 3]:
            st.image(img, caption=os.path.basename(img), width=300)
else:
    st.info("No frames for current video")
