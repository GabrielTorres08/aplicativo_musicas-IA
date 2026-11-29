import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.environ.get("API_KEY")
MODEL = os.environ.get("MODEL")

def perguntar(prompt):
    url = (
        f"https://generativelanguage.googleapis.com/v1beta/"
        f"models/{MODEL}:generateContent"
    )

    dados = {
        "contents": [
            {
                "parts": [
                    {"text": prompt}
                ]
            }
        ]
    }

    resposta = requests.post(
        url,
        headers={"x-goog-api-key": API_KEY},
        json=dados,
        timeout=60
    )

    resposta.raise_for_status()

    resultado = resposta.json()

    return resultado["candidates"][0]["content"]["parts"][0]["text"]



