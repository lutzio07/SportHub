def validar_registro(datos):
    errores = {}

    if not isinstance(datos, dict) or not datos:
        return {"body": "Se esperaba un JSON con los datos."}

    nombre = datos.get("nombre")
    email = datos.get("email")
    password = datos.get("password")

    if not isinstance(nombre, str) or not (1 <= len(nombre.strip()) <= 50):
        errores["nombre"] = "El nombre es obligatorio y debe tener hasta 50 caracteres."

    if not isinstance(email, str) or "@" not in email or "." not in email or len(email.strip()) > 255:
        errores["email"] = "El email presenta un formato inválido."

    if not isinstance(password, str) or not password.strip() or len(password) < 8:
        errores["password"] = "La contraseña debe tener al menos 8 caracteres."

    return errores

def validar_login(datos):
    errores = {}

    if not isinstance(datos, dict) or not datos:
        return {"body": "Se esperaba un JSON con los datos."}

    email = datos.get("email")
    password = datos.get("password")

    if not isinstance(email, str) or not email.strip():
        errores["email"] = "El email es obligatorio."

    if not isinstance(password, str) or not password:
        errores["password"] = "La contraseña es obligatoria."

    return errores