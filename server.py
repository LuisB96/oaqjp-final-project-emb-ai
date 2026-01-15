"""
Servidor Flask para la aplicación de detección de emociones.
Este módulo proporciona una interfaz web para analizar emociones en texto
utilizando la biblioteca Watson NLP.
"""

from flask import Flask, render_template, request
from EmotionDetection import emotion_detector

app = Flask("Emotion Detector")


@app.route("/emotionDetector")
def emotion_detector_route():
    """
    Ruta para procesar la detección de emociones.

    Recibe un parámetro textToAnalyze mediante GET y devuelve
    un string formateado con los puntajes de las emociones y
    la emoción dominante.

    Returns:
        str: Respuesta formateada con los resultados de la detección de emociones.
    """
    text_to_analyze = request.args.get('textToAnalyze')

    result = emotion_detector(text_to_analyze)

    if result['dominant_emotion'] is None:
        return "Invalid text! Please try again!"

    response_text = (
        f"For the given statement, the system response is "
        f"'anger': {result['anger']}, "
        f"'disgust': {result['disgust']}, "
        f"'fear': {result['fear']}, "
        f"'joy': {result['joy']} and "
        f"'sadness': {result['sadness']}. "
        f"The dominant emotion is {result['dominant_emotion']}."
    )

    return response_text


@app.route("/")
def render_index_page():
    """
    Ruta para renderizar la página principal de la aplicación.

    Returns:
        str: HTML de la página principal.
    """
    return render_template('index.html')


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
