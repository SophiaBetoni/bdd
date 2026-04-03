from livro_service import *

def test_buscar_por_autor():
    livros = [
        Livro("A", "Autor 1", 50, True),
        Livro("B", "Autor 2", 30, True)
    ]

    resultado = buscar_livros(livros, "Autor 1")

    assert len(resultado) == 1
    assert resultado[0].autor == "Autor 1"