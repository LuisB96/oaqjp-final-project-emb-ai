"""
Módulo de pruebas unitarias para la aplicación de detección de emociones.
Este módulo contiene pruebas para validar la función emotion_detector.
"""

import unittest
from EmotionDetection import emotion_detector


class TestEmotionDetector(unittest.TestCase):
    """Clase de pruebas para la función emotion_detector."""
    
    def test_joy(self):
        """Prueba que la emoción dominante sea 'joy' para una declaración alegre."""
        result = emotion_detector("I am glad this happened")
        self.assertEqual(result['dominant_emotion'], 'joy')
    
    def test_anger(self):
        """Prueba que la emoción dominante sea 'anger' para una declaración de enojo."""
        result = emotion_detector("I am really mad about this")
        self.assertEqual(result['dominant_emotion'], 'anger')
    
    def test_disgust(self):
        """Prueba que la emoción dominante sea 'disgust' para una declaración de desagrado."""
        result = emotion_detector("I feel disgusted just hearing about this")
        self.assertEqual(result['dominant_emotion'], 'disgust')
    
    def test_sadness(self):
        """Prueba que la emoción dominante sea 'sadness' para una declaración triste."""
        result = emotion_detector("I am so sad about this")
        self.assertEqual(result['dominant_emotion'], 'sadness')
    
    def test_fear(self):
        """Prueba que la emoción dominante sea 'fear' para una declaración de miedo."""
        result = emotion_detector("I am really afraid that this will happen")
        self.assertEqual(result['dominant_emotion'], 'fear')


if __name__ == '__main__':
    unittest.main()
