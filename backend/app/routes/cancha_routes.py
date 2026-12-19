from flask import Blueprint
from app.controllers import cancha_controller

canchas_bp = Blueprint('canchas', __name__)

@canchas_bp.route('/canchas')
def devolver_canchas():
    return cancha_controller.listar_canchas()
