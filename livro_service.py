from dataclasses import dataclass

@dataclass
class Livro:
    titulo: str
    autor: str
    preco: float
    disponivel: bool

def buscar_livros(livros, autor=None):
    return filtrar_por_autor(livros, autor)

def filtrar_por_autor(livros, autor):
    if not autor:
        return livros
    return [l for l in livros if l.autor.lower() == autor.lower()]