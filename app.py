import flask
from flask import request, jsonify
from Poo import eliminar_estudiante as eliminar_estudiante_class
from Poo import actualizar_estudiante as actualizar_estudiante_class
from Poo import Estudiantes


app = flask.Flask(__name__)
@app.route("/")
def root():
    return "Hello World!"

@app.route("/user/<user_id>")
def get_user(user_id):
    user = {"id": user_id, "name": "test", "telefono": "123456789"}
    query = request.args.get('query')
    if query:
        user['query'] = query
    return jsonify(user), 200

@app.route("/estudiantes", methods=["GET"])
def obtener_estudiantes():
    estudiantes = Estudiantes.obtener_estudiantes()
    return jsonify(estudiantes), 200

@app.route("/estudiantes", methods=["POST"])
def ingresar_estudiante():
    data = request.get_json()
    if not data:
        return jsonify({"error": "No se proporcionaron datos para ingresar"}), 400
    cedula = data.get("cedula")
    nombre = data.get("nombre")
    apellido = data.get("apellido")
    calificacion = data.get("calificacion")
    resultado = Estudiantes.ingresar_estudiante(cedula, nombre, apellido, calificacion)
    return jsonify(resultado), 200

@app.route("/estudiantes/<int:id>", methods=["PUT"])
def actualizar_estudiante(id):
    data = request.get_json()

    if not data:
        return jsonify({"error": "No se proporcionaron datos para actualizar"}), 400

    cedula = data.get("cedula")
    nombre = data.get("nombre")
    apellido = data.get("apellido")
    calificacion = data.get("calificacion")

    actualizar_estudiante_class(id, cedula, nombre, apellido, calificacion)
    return jsonify({
        "mensaje": f"Estudiante con id {id} actualizado correctamente"
    }), 200

@app.route("/estudiantes/<int:id>", methods=["DELETE"])
def eliminar_estudiante(id):
    eliminar_estudiante_class(id)
    return jsonify({"mensaje": f"Estudiante con id {id} eliminado correctamente"}), 200


if __name__ == '__main__':
    app.run(debug=True)