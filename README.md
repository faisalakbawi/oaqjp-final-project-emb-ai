# Final project

Emotion Detector (oaqjp-final-project-emb-ai)
Final project for the IBM "Build & Deploy AI Applications with Python & Flask" course.

A small Flask web app that sends text to the Watson NLP emotion model and returns the scores for anger, disgust, fear, joy and sadness plus the dominant emotion. Blank input returns "Invalid text! Please try again!".

- `EmotionDetection/emotion_detection.py`: the `emotion_detector` function
- `EmotionDetection/__init__.py`: package init
- `server.py`: Flask server (`/` and `/emotionDetector`)
- `test_emotion_detection.py`: unit tests
