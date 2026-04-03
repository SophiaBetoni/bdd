from flask import Flask, render_template, request
from livro_service import Livro, buscar_livros

app = Flask(__name__)

livros = [
    Livro("Livro A", "Autor 1", 50, True),
    Livro("Livro B", "Autor 2", 30, True),
    Livro("Livro C", "Autor 1", 70, False)
]

@app.route("/", methods=["GET", "POST"])
def home():
    resultado = []

    if request.method == "POST":
        autor = request.form.get("autor")
        resultado = buscar_livros(livros, autor)

    return render_template("index.html", livros=resultado)

if __name__ == "__main__":
    app.run(debug=True)