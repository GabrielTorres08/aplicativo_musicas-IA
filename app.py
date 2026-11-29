
from flask import Flask, render_template, request, session
import threading
import webbrowser
import subprocess
import shutil
import time
import os
import ast

from gemini_arc import perguntar
from layout_p import prompt_1
from yt_busca import buscar_youtube
from download_musicas import baixar_musicas

from memoria import (
    musicas_recentes,
    filtrar_musicas,
    registrar_musicas
)

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY")

PORT = 5000
URL = f"http://127.0.0.1:{PORT}"


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


@app.route("/buscar", methods=["POST"])
def buscar():

    gen = request.form.get("genero", "").strip()

    try:
        qnt = int(request.form.get("quantidade", 5))

        if qnt < 1:
            raise ValueError

    except ValueError:
        return render_template(
            "index.html",
            erro="Quantidade inválida."
        )

    if not gen:
        return render_template(
            "index.html",
            erro="Digite um gênero musical."
        )

    try:

        # 1. Recuperar histórico
        historico = musicas_recentes(gen)

        evitar = [
            item["nome"]
            for item in historico
        ]

        # 2. Criar prompt
        prompt = prompt_1(
            genero=gen,
            n_musicas=qnt,
            evitar=evitar
        )

        # 3. Consultar Gemini
        respostas = perguntar(prompt)

        lista_musicas = ast.literal_eval(respostas)

        if not isinstance(lista_musicas, list):
            raise ValueError("O Gemini não retornou uma lista.")

        if not all(isinstance(m, str) for m in lista_musicas):
            raise ValueError("Lista de músicas inválida.")

        # 4. Filtrar repetições
        lista_musicas = filtrar_musicas(
            lista_musicas,
            gen
        )

        lista_musicas = lista_musicas[:qnt]

        if not lista_musicas:
            return render_template(
                "index.html",
                erro="Nenhuma música nova encontrada."
            )

        # 5. Pesquisar no YouTube
        resultados = []

        for item in lista_musicas:

            try:
                musicas = buscar_youtube(
                    item,
                    quantidade=1
                )

                resultados.extend(musicas)

            except Exception as erro:
                print(f"Erro ao pesquisar {item}: {erro}")

        # 6. Salvar resultados temporariamente na sessão
        session["resultados"] = [
            {
                "titulo": musica["titulo"],
                "canal": musica["canal"],
                "link": musica["link"]
            }
            for musica in resultados
        ]

        session["genero"] = gen

        return render_template(
            "index.html",
            resultados=resultados,
            genero=gen,
            quantidade=qnt
        )

    except Exception as erro:

        return render_template(
            "index.html",
            erro=f"Erro no processamento: {erro}"
        )


@app.route("/baixar", methods=["POST"])
def baixar():

    resultados = session.get("resultados", [])
    gen = session.get("genero")

    if not resultados or not gen:
        return render_template(
            "index.html",
            erro="Nenhum resultado disponível para download."
        )

    links = [
        musica["link"]
        for musica in resultados
    ]

    try:

        # Downloads sem interação com input() do terminal
        baixadas = baixar_musicas(
            links,
            perguntar_limpeza=False
        )

        # 1. Identificar títulos dos links baixados
        musicas_baixadas = [
            musica["titulo"]
            for musica in resultados
            if musica["link"] in baixadas
        ]

        # 2. Registrar somente sucessos
        if musicas_baixadas:

            registrar_musicas(
                musicas_baixadas,
                gen
            )

        return render_template(
            "index.html",
            resultados=resultados,
            genero=gen,
            baixadas=musicas_baixadas,
            mensagem=(
                f"{len(musicas_baixadas)} música(s) "
                "baixada(s) e registrada(s) na memória."
                if musicas_baixadas
                else "Nenhum download concluído. Memória não alterada."
            )
        )

    except Exception as erro:

        return render_template(
            "index.html",
            resultados=resultados,
            genero=gen,
            erro=f"Erro durante os downloads: {erro}"
        )


def abrir_navegador():

    time.sleep(1)

    if "PREFIX" in os.environ and shutil.which("termux-open-url"):
        subprocess.run(["termux-open-url", URL])
    else:
        webbrowser.open(URL)


if __name__ == "__main__":

    threading.Thread(
        target=abrir_navegador,
        daemon=True
    ).start()

    app.run(
        host="127.0.0.1",
        port=PORT,
        debug=False
    )
