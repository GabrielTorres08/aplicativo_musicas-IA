
import os
from pathlib import Path
from dotenv import load_dotenv
import yt_dlp
import ffmpeg

load_dotenv()

def efetuar_download(link):
    # Obtém o diretório de download do .env
    output_dir = os.environ.get("CAMINHO_DOWNLOAD")

    # Diretório padrão caso a variável não exista
    if not output_dir:
        output_dir = str(Path(__file__).resolve().parent / "Automacao_musica")

    # Garante que a pasta existe
    os.makedirs(output_dir, exist_ok=True)

    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': os.path.join(output_dir, '%(title)s.%(ext)s'),
    }

    try:
        print(f"A descarregar para: {output_dir}...")

        # Download do áudio
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(link, download=True)
            arquivo = Path(ydl.prepare_filename(info))

        # Define o arquivo MP3 de saída
        arquivo_mp3 = arquivo.with_suffix(".mp3")

        # Conversão utilizando ffmpeg-python
        (
            ffmpeg
            .input(str(arquivo))
            .output(str(arquivo_mp3), audio_bitrate="192k")
            .run(overwrite_output=True, quiet=True)
        )

        # Remove o arquivo original após conversão
        if arquivo.exists() and arquivo != arquivo_mp3:
            arquivo.unlink()

        print(f"Download e conversão concluídos: {arquivo_mp3}")

    except Exception as e:
        print(f"Ocorreu um erro durante o download: {e}")
