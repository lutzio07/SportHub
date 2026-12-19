from flask import jsonify, current_app
import mysql.connector
from app.services import cancha_service

def listar_canchas():
    try:
        canchas = cancha_service.listar_canchas()
        return jsonify(canchas), 200
    except mysql.connector.Error as e:
        current_app.logger.error("Error al listar canchas: %s", e)
        return jsonify({"error": "Servicio no disponible"}), 503 