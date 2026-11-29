import json
import os
import unicodedata
from datetime import datetime, timedelta

ARQUIVO = "historico_musicas.json"
DIAS = 30


def normalizar(texto):
    texto = texto.casefold().strip()
    texto = unicodedata.normalize("NFD", texto)

    return "".join(
        c for c in texto
        if unicodedata.category(c) != "Mn"
    )


def carregar_memoria():
    if not os.path.exists(ARQUIVO):
        return []

    try:
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)

        return dados if isinstance(dados, list) else []

    except (json.JSONDecodeError, OSError):
        return []


def salvar_memoria(musicas):
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(
            musicas,
            arquivo,
            ensure_ascii=False,
            indent=4
        )


def musicas_recentes(genero=None):
    memoria = carregar_memoria()

    limite = datetime.now() - timedelta(days=DIAS)

    recentes = []

    for item in memoria:
        try:
            data = datetime.fromisoformat(item["data"])

            if data < limite:
                continue

            if genero:
                if normalizar(item["genero"]) != normalizar(genero):
                    continue

            recentes.append(item)

        except (ValueError, KeyError, TypeError):
            continue

    return recentes


def filtrar_musicas(lista, genero):
    recentes = musicas_recentes(genero)

    bloqueadas = {
        normalizar(item["nome"])
        for item in recentes
    }

    resultado = []
    ja_adicionadas = set()

    for musica in lista:
        chave = normalizar(musica)

        if chave not in bloqueadas and chave not in ja_adicionadas:
            resultado.append(musica)
            ja_adicionadas.add(chave)

    return resultado


def registrar_musicas(lista, genero):
    memoria = carregar_memoria()

    for musica in lista:
        memoria.append({
            "nome": musica,
            "genero": genero,
            "data": datetime.now().isoformat()
        })

    salvar_memoria(memoria)

