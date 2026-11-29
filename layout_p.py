def prompt_2(n_musicas=1, genero="pop", historico=None):
    return f"""
Recomende {n_musicas} do genero {genero} com as seguintes regras:

    1° O retorno deve ser uma lista python, SOMENTE umq lista python, sem nenhuma informação extra.
    2° Cada item deve ser uma musica no formato: 'nome_musica - nome_autor' .
    3° Use o historico(se existir) para recomdar musicas compatíveis ao gosto musical, use a data para não recomendar a mesma musica várias vezes. Não esqueça de que são {n_musicas} do genero {genero}.

    Historico:
    
    {historico}

"""



def prompt_1(genero, n_musicas, evitar=None):

    evitar = evitar or []

    return f"""
    Recomende exatamente {n_musicas} músicas
    do gênero musical: {genero}.

    NÃO recomende nenhuma destas músicas:
    {evitar}

    Retorne SOMENTE uma lista Python de strings.

    Cada música deve conter o nome e o artista.

    Exemplo:
    [
        "Bohemian Rhapsody - Queen",
        "Billie Jean - Michael Jackson"
    ]

    Não inclua explicações ou blocos Markdown.
    """

