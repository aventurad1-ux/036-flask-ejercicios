from flask import Flask, request

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def inicio():
    if request.method == "POST":
        nombre = request.form["nombre"]
        return f"Hola {nombre}, formulario enviado correctamente."

    return """
    <h2>Formulario</h2>

    <form method="POST">
        <label>Nombre:</label>
        <input type="text" name="nombre">
        <button type="submit">Enviar</button>
    </form>
    """


if __name__ == "__main__":
    app.run(debug=True)