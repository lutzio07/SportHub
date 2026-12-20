from argon2 import PasswordHasher
import mysql.connector
from app.repositories import usuario_repository

ph = PasswordHasher()

class EmailYaRegistrado(Exception):
    pass
    
def registrar_usuario(datos):
    nombre = datos["nombre"].strip()
    email = datos["email"].strip().lower()
    password_hash = ph.hash(datos["password"])
    try:
        return usuario_repository.crear_usuario(nombre, email, password_hash)
    except mysql.connector.IntegrityError as e:
        if e.errno == 1062:
            raise EmailYaRegistrado()
        raise
    