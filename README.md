# Final project

Emotion Detector (oaqjp-final-project-emb-ai)
Final project for the IBM "Build & Deploy AI Applications with Python & Flask" course.

A small Flask web app that sends text to the Watson NLP emotion model and returns the scores for anger, disgust, fear, joy and sadness plus the dominant emotion. Blank input returns "Invalid text! Please try again!".

- `EmotionDetection/emotion_detection.py`: the `emotion_detector` function
- `EmotionDetection/__init__.py`: package init
- `server.py`: Flask server (`/` and `/emotionDetector`)
- `test_emotion_detection.py`: unit tests

## Run the tests

```sh
python -m pip install 'requests>=2.32,<3'
python -m unittest discover -v
```

The unit tests use sample Watson responses to verify score parsing, dominant
emotion, and invalid input without network access. To test the five original
sentences against the real course endpoint, run
`python test_emotion_detection.py --live`. That separate smoke test requires
access to the Watson course service and is not part of CI.
