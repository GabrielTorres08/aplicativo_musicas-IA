from motor_download import efetuar_download
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

caminho = os.environ.get("CAMINHO_DOWNLOAD")

if not caminho:
    raise ValueError("CAMINHO_DOWNLOAD não foi definido no .env")

PASTA = Path(caminho)


def limpar_pasta():
    PASTA.mkdir(parents=True, exist_ok=True)

    arquivos = [
        arquivo for arquivo in PASTA.iterdir()
        if arquivo.is_file()
    ]

    if not arquivos:
        print("\nA pasta está vazia.")
        return

    print("\n--- MÚSICAS EXISTENTES ---")

    for i, arquivo in enumerate(arquivos, 1):
        print(f"{i}. {arquivo.name}")

    print(f"\nTotal: {len(arquivos)} arquivo(s)")

    opcao = input(
        "\nDeseja apagar os arquivos existentes? (s/n): "
    ).strip().lower()

    if opcao == "s":
        for arquivo in arquivos:
            try:
                arquivo.unlink()
                print("Apagado:", arquivo.name)
            except OSError as erro:
                print(f"Erro ao apagar {arquivo.name}: {erro}")

    else:
        print("Os arquivos existentes foram mantidos.")


def obter_estado_pasta():
    return {
        arquivo.name: (
            arquivo.stat().st_size,
            arquivo.stat().st_mtime
        )
        for arquivo in PASTA.iterdir()
        if arquivo.is_file()
    }


def baixar_musicas(links, perguntar_limpeza=True):

    PASTA.mkdir(parents=True, exist_ok=True)

    # Limpeza interativa somente no terminal
    if perguntar_limpeza:
        limpar_pasta()

    print("\n--- DOWNLOAD DAS MÚSICAS ---")

    links_baixados = []

    for i, link in enumerate(links, 1):

        print(f"\nProcessando link {i}/{len(links)}")
        print(link)

        estado_anterior = obter_estado_pasta()

        try:

            efetuar_download(link=link)

            estado_atual = obter_estado_pasta()

            arquivos_alterados = [
                nome
                for nome, estado in estado_atual.items()
                if nome not in estado_anterior
                or estado != estado_anterior[nome]
            ]

            if arquivos_alterados:

                links_baixados.append(link)

                print("\nDownload detectado como concluído!")

                for nome in arquivos_alterados:
                    print("Arquivo:", nome)

            else:
                print(
                    "\nNenhum arquivo novo ou alterado foi detectado."
                )

        except Exception as erro:
            print(f"Erro no download: {erro}")

    print("\n--- PROCESSAMENTO FINALIZADO ---")

    print(
        f"Downloads detectados: "
        f"{len(links_baixados)}/{len(links)}"
    )

    print("Pasta:", PASTA)

    return links_baixados


# Exemplo de utilização pelo terminal
if __name__ == "__main__":

    links = [
        "LINK_DE_AUDIO_AUTORIZADO_1",
        "LINK_DE_AUDIO_AUTORIZADO_2"
    ]

    baixados = baixar_musicas(
        links,
        perguntar_limpeza=True
    )

    print("\nLinks baixados:", baixados)
