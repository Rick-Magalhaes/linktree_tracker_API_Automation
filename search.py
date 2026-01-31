import requests
from config import SERP_API_KEY, SERP_ENDPOINT

def buscar_linktrees(query, start=0):
    params = {
        "engine": "google",
        "q": query,
        "api_key": SERP_API_KEY,
        "num": 10,
        "start": start
    }

    resposta = requests.get(SERP_ENDPOINT, params=params)
    dados = resposta.json()

    resultados = []

    for item in dados.get("organic_results", []):
        link = item.get("link")
        if link:
            resultados.append(link)

    return resultados
