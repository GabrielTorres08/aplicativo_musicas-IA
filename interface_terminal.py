
from gemini_arc import perguntar
from layout_p import prompt_1
from yt_busca import buscar_youtube
from download_musicas import baixar_musicas

from memoria import (
    musicas_recentes,
    filtrar_musicas,
    registrar_musicas
)

import ast


def main():

    # 1. Dados do usuário
    gen = input("Digite o gênero da música: ")

    try:
        qnt = int(input("Digite a quantidade de músicas: "))

        if qnt < 1:
            raise ValueError("A quantidade deve ser maior que zero.")

    except ValueError as erro:
        print("Quantidade inválida:", erro)
        return

    # 2. Recuperar histórico do gênero
    historico = musicas_recentes(gen)

    evitar = [
        item["nome"]
        for item in historico
    ]

    print(f"\nMúsicas já recomendadas recentemente: {len(evitar)}")

    # 3. Criar prompt
    prompt = prompt_1(
        genero=gen,
        n_musicas=qnt,
        evitar=evitar
    )

    try:
        # 4. Consultar Gemini
        respostas = perguntar(prompt)

        print("\nGemini:", respostas)

        lista_musicas = ast.literal_eval(respostas)

        if not isinstance(lista_musicas, list):
            raise ValueError("O Gemini não retornou uma lista.")

        if not all(isinstance(m, str) for m in lista_musicas):
            raise ValueError("Existem elementos inválidos na lista.")

        # 5. Filtrar repetições
        lista_musicas = filtrar_musicas(
            lista_musicas,
            gen
        )

        lista_musicas = lista_musicas[:qnt]

        if not lista_musicas:
            print("\nNenhuma música nova encontrada.")
            return

        # 6. Pesquisar músicas no YouTube
        resultados = []

        print("\n--- PESQUISANDO NO YOUTUBE ---")

        for item in lista_musicas:

            try:
                musicas = buscar_youtube(
                    item,
                    quantidade=1
                )

                resultados.extend(musicas)

            except Exception as erro:
                print(f"Erro ao pesquisar {item}: {erro}")

        # 7. Exibir resultados
        print("\n--- RESULTADOS ---")

        for musica in resultados:

            print("\nTítulo:", musica["titulo"])
            print("Canal:", musica["canal"])
            print("Link:", musica["link"])

        # 8. Reunir links
        links = [
            musica["link"]
            for musica in resultados
        ]

        # 9. Perguntar sobre os downloads
        if links:

            opcao = input(
                "\nDeseja baixar as músicas encontradas? (s/n): "
            ).strip().lower()

            if opcao == "s":

                baixadas = baixar_musicas(links)

                # 10. Registrar somente músicas baixadas
                if baixadas:

                    links_baixados = set(baixadas)

                    musicas_baixadas = [
                        musica["titulo"]
                        for musica in resultados
                        if musica["link"] in links_baixados
                    ]

                    if musicas_baixadas:
                        registrar_musicas(
                            musicas_baixadas,
                            gen
                        )

                        print(
                            f"\n{len(musicas_baixadas)} "
                            "música(s) registrada(s) na memória."
                        )
                    else:
                        print("\nNenhuma música foi registrada.")

                else:
                    print("\nNenhum download concluído. Memória não alterada.")

            else:
                print("\nDownload cancelado. Memória não alterada.")

        else:
            print("\nNenhum link foi encontrado.")

    except Exception as erro:
        print("\nErro no programa:", erro)


if __name__ == "__main__":
    main()

