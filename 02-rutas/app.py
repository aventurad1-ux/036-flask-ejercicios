from flask import Flask

app = Flask(__name__)


@app.route("/")
def inicio():
    return "Bienvenido a mi aplicación Flask."


@app.route("/contacto")
def contacto():
    return "Esta es la página de contacto."


@app.route("/cursos")
def cursos():
    return "Aquí se muestran los cursos disponibles."


if __name__ == "__main__":
    app.run(debug=True)