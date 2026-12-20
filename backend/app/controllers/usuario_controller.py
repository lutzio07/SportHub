from flask import request, jsonify, current_app
import mysql.connector
from app.validators import usuario_validator
from app.services import usuario_service
from app.services.usuario_service import EmailYaRegistrado

def registrar():
    datos = request.get_json(silent=True)
    errores = usuario_validator.validar_registro(datos)
    if errores:
        return jsonify({"errores": errores}), 400
    try:
        usuario_id = usuario_service.registrar_usuario(datos)
        return jsonify({"id": usuario_id}), 201
    except EmailYaRegistrado:
        return jsonify({"error": "El email ya está registrado."}), 409
    except mysql.connector.Error as e:
        current_app.logger.error("Error al registrar usuario: %s", e)
        return jsonify({"error": "Servicio no disponible"}), 503