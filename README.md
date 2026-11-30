
# 🎵 Aplicativo de Músicas com IA

Aplicativo desenvolvido em Python que utiliza inteligência artificial para recomendar músicas com base no gênero musical escolhido pelo usuário. O sistema integra o Google Gemini para geração de recomendações, o YouTube para pesquisa de músicas e módulos próprios para gerenciamento de downloads e memória musical.

## 📌 Sobre o projeto

O Aplicativo de Músicas com IA busca automatizar o processo de descoberta de músicas. Através de um gênero musical e da quantidade desejada, o usuário recebe sugestões geradas por inteligência artificial, encontra os resultados no YouTube e pode realizar o download dos áudios.

O sistema também possui uma memória local que registra músicas baixadas anteriormente, ajudando a reduzir repetições nas próximas recomendações.

### ✨ Funcionalidades

- 🤖 Recomendações musicais geradas por inteligência artificial.
- 🎵 Escolha de gênero musical.
- 🔢 Definição da quantidade de músicas desejada.
- 🔎 Pesquisa de músicas no YouTube.
- 📥 Download de áudios.
- 🧠 Sistema de memória musical local.
- 🔄 Filtragem de músicas repetidas.
- 🌐 Interface web utilizando Flask.
- 💻 Módulo de utilização pelo terminal.

---

## 🛠️ Tecnologias utilizadas

| Tecnologia | Utilização |
|---|---|
| Python | Linguagem principal |
| Flask | Servidor web e rotas |
| Google Gemini | Geração de recomendações musicais |
| yt-dlp | Ferramenta utilizada no processo de obtenção de áudio |
| HTML | Estrutura da interface |
| JSON | Armazenamento do histórico musical |
| python-dotenv | Gerenciamento de variáveis de ambiente |

---

## 📂 Estrutura do projeto

```text
aplicativo_musicas-IA/
│
├── templates/
│   └── index.html
│
├── app.py
├── gemini_arc.py
├── layout_p.py
├── yt_busca.py
├── download_musicas.py
├── motor_download.py
├── memoria.py
├── interface_terminal.py
│
├── .env
├── .env.example
└── .gitignore
```

### 📄 Descrição dos arquivos

| Arquivo | Descrição |
|---|---|
| `app.py` | Aplicação principal Flask, responsável pelas rotas, sessões e integração entre os módulos. |
| `gemini_arc.py` | Responsável pela comunicação com o Google Gemini. |
| `layout_p.py` | Organiza e constrói os prompts enviados à inteligência artificial. |
| `yt_busca.py` | Realiza pesquisas de músicas no YouTube. |
| `download_musicas.py` | Gerencia o processo de download e a pasta de destino. |
| `motor_download.py` | Executa o mecanismo de download. |
| `memoria.py` | Gerencia o histórico musical e a filtragem de músicas repetidas. |
| `interface_terminal.py` | Interface e fluxo de utilização pelo terminal. |
| `templates/index.html` | Interface HTML da aplicação web. |
| `.env` | Armazena configurações e variáveis de ambiente. |
| `.env.example` | Exemplo das variáveis de ambiente necessárias. |
| `.gitignore` | Define arquivos e pastas que não devem ser enviados ao Git. |

---

## ⚙️ Como o projeto funciona

O sistema funciona através da integração entre diferentes módulos, cada um responsável por uma etapa do processamento.

### 🔄 Fluxo de funcionamento

1. O usuário acessa a interface web.
2. Escolhe o gênero musical.
3. Define a quantidade de músicas.
4. O sistema consulta a memória musical.
5. O prompt é construído com as informações da solicitação.
6. O Gemini gera uma lista de músicas.
7. O sistema filtra músicas repetidas.
8. Os títulos são pesquisados no YouTube.
9. Os resultados são apresentados na interface.
10. O usuário solicita o download.
11. Os áudios são processados e armazenados na pasta configurada.
12. Os downloads concluídos são registrados na memória musical.

---

## 🧩 Funcionamento dos módulos

### `app.py` — Aplicação principal

O `app.py` funciona como o núcleo da aplicação web.

É responsável por:

- Inicializar o servidor Flask.
- Gerenciar as rotas.
- Receber os dados enviados pela interface.
- Integrar os diferentes módulos.
- Gerenciar sessões.
- Processar as solicitações de pesquisa.
- Gerenciar os downloads.
- Retornar os resultados para a interface.

#### Principais rotas

| Rota | Método | Função |
|---|---|---|
| `/` | GET | Exibe a interface inicial. |
| `/buscar` | POST | Recebe os parâmetros, gera recomendações e pesquisa no YouTube. |
| `/baixar` | POST | Processa os downloads e registra os sucessos. |

### `gemini_arc.py` — Integração com IA

Responsável pela comunicação com o Google Gemini.

Recebe o prompt preparado pelo sistema, envia a solicitação à inteligência artificial e retorna a resposta para processamento.

### `layout_p.py` — Construção do prompt

Organiza as instruções enviadas ao Gemini.

O prompt é construído com base em:

- Gênero musical.
- Quantidade de músicas desejada.
- Músicas que devem ser evitadas.

### `yt_busca.py` — Pesquisa no YouTube

Realiza pesquisas de músicas no YouTube a partir dos títulos sugeridos pela IA.

Organiza os resultados encontrados, incluindo informações como título, canal e link do vídeo.

### `download_musicas.py` — Gerenciamento de downloads

Responsável pelo gerenciamento do processo de download.

Entre suas funções estão:

- Organizar os downloads.
- Verificar arquivos existentes.
- Gerenciar a pasta de destino.
- Identificar arquivos novos ou alterados.
- Processar os links recebidos.
- Retornar os downloads identificados como concluídos.

### `motor_download.py` — Motor de download

Executa o mecanismo utilizado para realizar os downloads.

É acionado pelo módulo de gerenciamento de downloads, mantendo a execução do download separada da organização do processo.

### `memoria.py` — Sistema de memória

Gerencia o histórico de músicas baixadas.

O histórico é armazenado localmente em um arquivo JSON, permitindo que o sistema consulte músicas registradas anteriormente.

O sistema utiliza um período de consulta de 30 dias para ajudar a evitar recomendações repetidas.

A filtragem considera:

- Músicas registradas anteriormente.
- Normalização dos nomes.
- Diferenças entre maiúsculas e minúsculas.
- Diferenças de acentuação.
- Duplicações na própria lista de recomendações.

O histórico é atualizado com músicas cujos downloads foram identificados como concluídos.

### `interface_terminal.py` — Interface de terminal

Possibilita a utilização do projeto através do terminal, oferecendo um fluxo alternativo à interface web, conforme a implementação do módulo.

---

## 🧠 Sistema de memória musical

O sistema utiliza um arquivo JSON local para armazenar informações sobre músicas baixadas.

### Exemplo de registro

```json
[
    {
        "nome": "Nome da música",
        "genero": "Rock",
        "data": "2026-11-30T13:00:00"
    }
]
```

### Como funciona?

1. O sistema consulta o histórico.
2. Identifica músicas registradas nos últimos 30 dias.
3. Utiliza esses registros para orientar as recomendações.
4. Filtra músicas repetidas.
5. Registra os downloads identificados como concluídos.

A memória é local e não utiliza um banco de dados remoto.

---

## 🚀 Instalação

### 1. Pré-requisitos

Antes de instalar, você precisará de:

- Python instalado.
- Git (opcional).
- Uma chave de API do Google Gemini.
- Acesso à internet.

### 2. Clonar o repositório

```bash
git clone https://github.com/GabrielTorres08/aplicativo_musicas-IA.git
```

Entre na pasta:

```bash
cd aplicativo_musicas-IA
```

### 3. Criar ambiente virtual

#### Windows

```powershell
python -m venv .venv
```

Ativar:

```powershell
.venv\Scripts\Activate.ps1
```

#### Linux / Termux

```bash
python -m venv .venv
```

Ativar:

```bash
source .venv/bin/activate
```

### 4. Instalar dependências

Caso o projeto possua um `requirements.txt`:

```bash
pip install -r requirements.txt
```

Caso contrário, instale as dependências utilizadas pelos módulos do projeto.


### 5. Configurar variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto.

Utilize o `.env.example` como referência, se disponível.

Exemplo:

```dotenv
API_KEY=SUA_CHAVE_GEMINI
MODEL=MODELO_GEMINI
CAMINHO_DOWNLOAD=C:\Users\Usuario\Music\MusicasIA
YOUTUBE_API_KEY=SUA_CHAVE_YOUTUBE
FLASK_SECRET_KEY=SUA_CHAVE_SECRETA
```

#### Descrição das variáveis

| Variável | Descrição |
|---|---|
| `API_KEY` | Chave de API utilizada na integração com a IA. |
| `MODEL` | Modelo de IA configurado. |
| `CAMINHO_DOWNLOAD` | Caminho da pasta onde os arquivos serão armazenados. |
| `YOUTUBE_API_KEY` | Variável de configuração relacionada à API do YouTube, conforme o arquivo de exemplo. |
| `FLASK_SECRET_KEY` | Chave secreta utilizada pelo Flask para assinar e proteger sessões e outros mecanismos de segurança. |

#### Gerando uma FLASK_SECRET_KEY

Você pode gerar uma chave segura utilizando o próprio Python:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Copie o valor gerado e coloque-o no arquivo `.env`:

```dotenv
FLASK_SECRET_KEY=cole_a_chave_gerada_aqui
```

> ⚠️ Não utilize uma chave previsível. Gere uma chave aleatória e mantenha-a em segredo.

> 🔐 Nunca compartilhe seu arquivo `.env` ou publique suas chaves de API em repositórios públicos. Mantenha o arquivo protegido pelo `.gitignore`.

---

## ▶️ Executando o projeto

Após instalar as dependências e configurar o ambiente:

```bash
python app.py
```

O servidor Flask será iniciado.

Acesse pelo navegador:

```text
http://127.0.0.1:5000
```

---

## 📖 Como utilizar

### 1. Acessar a interface

Abra o endereço local do servidor no navegador.

### 2. Escolher o gênero musical

Informe o gênero que deseja explorar.

Exemplos:

- Rock
- Pop
- Rap
- MPB
- Sertanejo
- Reggae
- Jazz
- Eletrônica
- Forró

### 3. Definir a quantidade

Informe a quantidade de músicas desejada.

### 4. Solicitar recomendações

Envie o formulário para iniciar o processamento.

O sistema irá gerar recomendações, filtrar músicas repetidas e pesquisar os títulos no YouTube.

### 5. Visualizar os resultados

Os resultados serão apresentados na interface, contendo informações sobre as músicas encontradas.

### 6. Baixar as músicas

Utilize a opção de download disponibilizada na interface.

Os arquivos serão armazenados na pasta configurada em `CAMINHO_DOWNLOAD`.

### 7. Atualização da memória

Após os downloads identificados como concluídos, as músicas correspondentes serão registradas no histórico musical.

---

## ⚠️ Tratamento de erros

O sistema possui verificações para lidar com algumas situações durante o processamento.

| Situação | Comportamento |
|---|---|
| Gênero não informado | Exibe uma mensagem solicitando o gênero. |
| Quantidade inválida | Exibe uma mensagem de erro. |
| Resposta inválida do Gemini | O processamento pode ser interrompido. |
| Nenhuma música nova | Informa que não foram encontradas novas músicas. |
| Erro na pesquisa | O erro é tratado durante a pesquisa individual. |
| Nenhum resultado para download | Informa que não há resultados disponíveis. |
| Download não concluído | A música não é registrada como sucesso. |
| Erro no download | Exibe uma mensagem de erro. |

---

## 🔒 Segurança e privacidade

- Não compartilhe suas chaves de API.
- Não publique o arquivo `.env`.
- Mantenha o `.gitignore` atualizado.
- Utilize uma chave de sessão segura caso o servidor seja disponibilizado publicamente.
- Evite expor o servidor local diretamente à internet sem medidas de segurança.
- Tenha cuidado com arquivos baixados e permissões de armazenamento.
- O histórico musical é armazenado localmente.

---

## ⚠️ Limitações

- A geração de recomendações depende da disponibilidade da API de IA.
- A pesquisa depende da disponibilidade do YouTube e das ferramentas utilizadas.
- A IA pode retornar informações incorretas ou músicas inexistentes.
- O sistema de memória não garante a eliminação de todas as repetições.
- O histórico é local e não compartilhado entre dispositivos.
- O download depende das condições de acesso aos conteúdos e do funcionamento do motor de download.

---

## 📜 Direitos autorais

Este projeto é destinado ao aprendizado, automação e utilização de conteúdos autorizados.

O download e a utilização de músicas devem respeitar os direitos autorais, os termos dos serviços envolvidos e as permissões aplicáveis.

---

## 👨‍💻 Desenvolvedor

**Gabriel Torres**

Projeto desenvolvido utilizando Python, inteligência artificial e automação para facilitar a descoberta de músicas.

🔗 GitHub: [GabrielTorres08](https://github.com/GabrielTorres08)

---

## ⭐ Contribuições

Sugestões, melhorias e contribuições são bem-vindas.

Caso queira contribuir:

1. Faça um fork do repositório.
2. Crie uma branch para sua alteração.
3. Realize as modificações.
4. Envie um Pull Request.

---

<p align="center">
  Desenvolvido com Python e inteligência artificial 🎵
</p>

