import requests
import os
import os
from dotenv import load_dotenv

load_dotenv()

YOUTUBE_API_KEY = os.environ.get("YOUTUBE_API_KEY")

def buscar_youtube(pesquisa, quantidade=1):

    url = "https://www.googleapis.com/youtube/v3/search"

    parametros = {
        "part": "snippet",
        "q": pesquisa,
        "type": "video",
        "maxResults": quantidade,
        "regionCode": "BR",
        "relevanceLanguage": "pt",
        "key": YOUTUBE_API_KEY
    }

    resposta = requests.get(
        url,
        params=parametros,
        timeout=30
    )

    resposta.raise_for_status()

    dados = resposta.json()

    resultados = []

    for item in dados.get("items", []):

        video_id = item["id"]["videoId"]
        titulo = item["snippet"]["title"]
        canal = item["snippet"]["channelTitle"]

        resultados.append({
            "titulo": titulo,
            "canal": canal,
            "link": f"https://www.youtube.com/watch?v={video_id}"
        })

    return resultados




# Teste
if __name__ == "__main__":
    msc = input("Digite uma música para pesquisar: ")
    musicas = buscar_youtube(msc)

    for musica in musicas:
        print("\nTítulo:", musica["titulo"])
        print("Canal:", musica["canal"])
        print("Link:", musica["link"])

