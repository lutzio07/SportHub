from app.config.database import get_connection

def obtener_canchas_activas():
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT id, nombre, tipo, precio_hora FROM canchas WHERE canchas.activa = True ORDER BY precio_hora DESC, nombre")
        return cursor.fetchall()
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()