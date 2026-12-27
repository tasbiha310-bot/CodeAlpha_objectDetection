# CodeAlpha_objectDetection
🤖 Object Detection and Tracking

Project Overview

Object Detection and Tracking is a computer vision project developed using Python, OpenCV, and the YOLO object detection model.

The project detects objects in images and tracks moving objects in video streams. It uses a pretrained YOLO11n model for object detection and ByteTrack for object tracking.

Features

1. Image Object Detection

- Detects multiple objects in images.
- Identifies recognized object categories.
- Displays bounding boxes around detected objects.
- Shows object confidence scores.

2. Video Object Detection and Tracking

- Processes video files frame by frame.
- Detects objects in moving scenes.
- Assigns tracking IDs to detected objects.
- Uses ByteTrack to maintain object identities across frames.
- Displays annotated video output.

Technologies and Libraries

- Python
- OpenCV
- Ultralytics YOLO11n
- ByteTrack
- Streamlit (installed for planned interface development)

Project Structure

CodeAlpha_ObjectDetection/
│
├── detect.py
├── tracking.py
├── images/
│   ├── sample1.jpg
│   ├── sample2.jpg
│   └── sample3.jpg
│
├── videos/
│   ├── road_video.mp4
│   ├── people_video.mp4
│   └── street_video.mp4
│
└── README.md

Note: The video and image filenames are examples. Keep the structure consistent with your actual project files.

Installation and Setup

1. Clone the Repository

git clone YOUR_REPOSITORY_URL

2. Open the Project Folder

cd CodeAlpha_ObjectDetection

3. Install Dependencies

py -m pip install ultralytics opencv-python streamlit

4. Run Image Detection

Make sure your sample images are inside the "images" folder.

py detect.py

5. Run Video Tracking

Place your video in the project folder or update the video path in "tracking.py".

py tracking.py

Press Q to close the video window.

Model Information

- YOLO11n: A pretrained lightweight object detection model.
- ByteTrack: An object tracking algorithm used to associate detected objects across video frames.
- The pretrained model weights are downloaded automatically when needed.

Learning Outcomes

- Understanding computer vision concepts.
- Working with pretrained object detection models.
- Processing images and videos using OpenCV.
- Understanding object tracking and tracking IDs.
- Learning how detection and tracking work together.

Purpose

This project was developed as part of the CodeAlpha AI Internship to gain practical experience in object detection, computer vision, and object tracking.

---

Developed by: Tasbiha
Internship: CodeAlpha AI Internship
