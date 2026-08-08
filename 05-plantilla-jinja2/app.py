from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def inicio():
    nombre = "Estuardo"
    return render_template("inicio.html", nombre=nombre)


if __name__ == "__main__":
    app.run(debug=True)