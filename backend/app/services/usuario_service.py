from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
import mysql.connector
import datetime
import jwt
from app.repositories import usuario_repository
from app.config.config import SECRET_KEY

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
    
class CredencialesInvalidas(Exception):
    pass

class CuentaBloqueada(Exception):
    pass

def autenticar(datos):
    email = datos["email"].strip().lower()
    usuario = usuario_repository.obtener_por_email(email)
    if usuario is None:
        raise CredencialesInvalidas()
    try:
        ph.verify(usuario["password_hash"], datos["password"])
    except VerifyMismatchError:
        raise CredencialesInvalidas()
    if not usuario["activo"]:
        raise CuentaBloqueada()
    vence = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(minutes=30)
    payload = {"sub": str(usuario["id"]), "rol": usuario["rol"], "exp": vence}
    return jwt.encode(payload, SECRET_KEY, algorithm="HS256")