"""
Módulo de detección de emociones usando Watson NLP.
Este módulo contiene funciones para analizar emociones en texto.
"""

import requests
import json


def emotion_detector(text_to_analyze):
    """
    Analiza el texto proporcionado y detecta las emociones presentes.
    
    Args:
        text_to_analyze (str): El texto a analizar para detectar emociones.
        
    Returns:
        dict: Un diccionario con los puntajes de cada emoción y la emoción dominante.
              Las emociones incluidas son: anger, disgust, fear, joy, sadness.
    """
    # URL del servicio Watson NLP para detección de emociones
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    
    # Headers requeridos para la solicitud
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    
    # Formato JSON de entrada
    input_json = {"raw_document": {"text": text_to_analyze}}
    
    # Realizar la solicitud POST
    response = requests.post(url, json=input_json, headers=headers)
    
    # Verificar si la respuesta tiene status_code 400 (entrada inválida)
    if response.status_code == 400:
        return {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None
        }
    
    # Convertir la respuesta a diccionario
    response_dict = json.loads(response.text)
    
    # Extraer las emociones del resultado
    emotions = response_dict['emotionPredictions'][0]['emotion']
    
    # Obtener los puntajes de cada emoción
    anger_score = emotions['anger']
    disgust_score = emotions['disgust']
    fear_score = emotions['fear']
    joy_score = emotions['joy']
    sadness_score = emotions['sadness']
    
    # Crear diccionario con las emociones
    emotion_scores = {
        'anger': anger_score,
        'disgust': disgust_score,
        'fear': fear_score,
        'joy': joy_score,
        'sadness': sadness_score
    }
    
    # Encontrar la emoción dominante (la que tiene el puntaje más alto)
    dominant_emotion = max(emotion_scores, key=emotion_scores.get)
    
    # Retornar el resultado formateado
    return {
        'anger': anger_score,
        'disgust': disgust_score,
        'fear': fear_score,
        'joy': joy_score,
        'sadness': sadness_score,
        'dominant_emotion': dominant_emotion
    }
