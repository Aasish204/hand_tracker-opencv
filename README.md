# ✋ Real-Time Hand Tracking using OpenCV & MediaPipe

A Python-based computer vision project that detects and tracks hand landmarks in real time using a webcam. The project uses OpenCV for video capture and image processing, and MediaPipe for hand landmark detection.

## 📌 Project Overview

This project captures live video from a webcam, processes each frame, and detects hand landmarks using MediaPipe Hands.

Once a hand is detected, the program identifies its landmarks and connections and visualizes them directly on the video feed. It also calculates and displays the real-time FPS (Frames Per Second) to monitor processing performance.

## ✨ Features

- **Real-Time Hand Tracking:** Detects and tracks hands through a webcam.
- **21 Hand Landmarks:** Identifies key points on each detected hand.
- **Landmark Visualization:** Draws hand landmarks and connections using MediaPipe.
- **Mirror View:** Horizontally flips the camera feed for a natural mirror-like experience.
- **FPS Monitoring:** Displays real-time processing speed on the video feed.
- **Custom Drawing Style:** Uses green landmarks with customizable thickness and size.
- **Keyboard Control:** Press `A` to stop the program and close the camera window.

## 🛠️ Technologies Used

- **Python** – Core programming language.
- **OpenCV** – Webcam access, video capture, image processing, and display.
- **MediaPipe** – Real-time hand detection and landmark tracking.

## 🚀 Future Improvements

- Add hand gesture recognition.
- Implement finger counting.
- Detect and classify different hand gestures.
- Use hand tracking to control system operations.
