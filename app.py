from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def inicio():
    return jsonify({"mensaje": "Hola desde Flask en Docker"})


@app.route("/salud")
def salud():
    return jsonify({"estado": "ok"})


if __name__ == "__main__":
    # host 0.0.0.0 es necesario para que sea accesible desde fuera del contenedor
    app.run(host="0.0.0.0", port=5000)