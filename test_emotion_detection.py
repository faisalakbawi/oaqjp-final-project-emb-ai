import json
import unittest
from unittest.mock import Mock, patch

from EmotionDetection.emotion_detection import emotion_detector


CASES = [
    ('I am glad this happened', 'joy'),
    ('I am really mad about this', 'anger'),
    ('I feel disgusted just hearing about this', 'disgust'),
    ('I am so sad about this', 'sadness'),
    ('I am really afraid that this will happen', 'fear'),
]
EMOTIONS = ('anger', 'disgust', 'fear', 'joy', 'sadness')


class TestEmotionDetector(unittest.TestCase):
    def test_emotion_detector(self):
        for text, expected in CASES:
            with self.subTest(emotion=expected):
                scores = dict.fromkeys(EMOTIONS, 0.025)
                scores[expected] = 0.9
                reply = Mock(status_code=200, text=json.dumps({
                    'emotionPredictions': [{'emotion': scores}],
                }))
                with patch('EmotionDetection.emotion_detection.requests.post', return_value=reply) as post:
                    result = emotion_detector(text)
                self.assertEqual(result, {**scores, 'dominant_emotion': expected})
                post.assert_called_once()
                self.assertEqual(post.call_args.kwargs['json'], {'raw_document': {'text': text}})
                self.assertEqual(post.call_args.kwargs['timeout'], 30)

    def test_handles_invalid_input_response(self):
        with patch('EmotionDetection.emotion_detection.requests.post', return_value=Mock(status_code=400)):
            result = emotion_detector('')
        self.assertEqual(result, dict.fromkeys((*EMOTIONS, 'dominant_emotion')))


def live_smoke_test():
    """Check sentiment predictions end to end against the Watson course endpoint."""
    for text, expected in CASES:
        actual = emotion_detector(text)['dominant_emotion']
        if actual != expected:
            raise AssertionError(f'Expected {expected}, got {actual}')
    print('Watson live smoke: all five predictions matched')


if __name__ == '__main__':
    import sys
    if sys.argv[1:] == ['--live']:
        live_smoke_test()
    else:
        unittest.main()
