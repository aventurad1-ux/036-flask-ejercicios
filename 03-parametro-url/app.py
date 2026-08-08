from flask import Flask

app = Flask(__name__)


@app.route("/estudiante/<nombre>")
def estudiante(nombre):
    return f"Hola {nombre}, bienvenido a Flask."


if __name__ == "__main__":
    app.run(debug=True)