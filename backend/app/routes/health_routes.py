from flask import Blueprint, jsonify, current_app
import mysql.connector
from app.config.database import get_connection

health_bp = Blueprint('health', __name__)

@health_bp.route('/health')
def health():
    return jsonify({'status': 'ok'})


@health_bp.route('/health/db')
def health_db():
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT 1")
        cursor.fetchone()
        return jsonify({"status": "ok", "database": "connected"})
    except mysql.connector.Error as e:
        current_app.logger.error("Error de base de datos: %s", e)
        return jsonify({"status": "error", "database": "unavailable"}), 503
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()