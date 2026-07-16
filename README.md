# CodeAlpha AI Tasks

This repository contains three AI projects built during my internship at CodeAlpha
Each project focuses on a different area of artificial intelligence, from natural language processing to computer vision

---

## Task 1 - Language Translation Tool

A web app that translates text into 100+ languages using Google Translate. The app also includes a text-to-speech feature that reads the translated text out loud

### Features
- Translate text to 100+ languages
- Auto language detection
- Text-to-speech for translated text
- Copy translated text with one click

### Technologies Used
- Python
- Streamlit
- deep-translator
- gTTS (Google Text-to-Speech)

### Run
streamlit run "Language Translation Tool/code.py"

---

## Task 2 - PC Building Helper Chatbot

A chatbot that answers questions about building a PC
The chatbot uses NLP techniques to find the most relevant answer from a list of FAQs

### Features
- Answers FAQs about PC components
- Uses TF-IDF and cosine similarity to find the best answer
- Simple and clean chat UI
- Handles greetings and unknown questions

### Technologies Used
- Python
- Streamlit
- NLTK
- scikit-learn

### Run
streamlit run "Chatbot for FAQs/code.py"

---

## Task 4 - Object Detection and Tracking

A real-time object detection and tracking app that uses a webcam to detect and track objects
Each detected object is assigned a unique ID that stays consistent across frames

### Features
- Real-time object detection using webcam
- Draws bounding boxes around detected objects
- Tracks objects and assigns unique IDs
- Supports 80+ object classes

### Technologies Used
- Python
- OpenCV
- Ultralytics YOLOv11

### Note
The YOLO model file will be downloaded automatically the first time you run the script. No need to download it manually

### Run
python "Object Detection/code.py"

---

## Installation

1. Clone the repository
git clone https://github.com/MrwanAmr185/codealpha_tasks

2. Install dependencies
pip install streamlit deep-translator gtts nltk scikit-learn opencv-python ultralytics
