from app.repositories import cancha_repository

def listar_canchas():
    return cancha_repository.obtener_canchas_activas()
