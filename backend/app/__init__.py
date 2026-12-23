from flask import Flask
from flask_cors import CORS

# Importación de Blueprints
from app.routes.health_routes import health_bp
from app.routes.cancha_routes import canchas_bp
from app.routes.usuario_routes import usuarios_bp

app = Flask(__name__)

CORS(app, origins=["http://127.0.0.1:5500", "http://localhost:5500"])

app.register_blueprint(health_bp)
app.register_blueprint(canchas_bp)
app.register_blueprint(usuarios_bp)