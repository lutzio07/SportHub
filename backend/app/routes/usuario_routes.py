from flask import Blueprint
from app.controllers import usuario_controller

usuarios_bp = Blueprint('usuarios', __name__)

@usuarios_bp.route('/usuarios', methods=['POST'])
def crear_usuario():
    return usuario_controller.registrar()