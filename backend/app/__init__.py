from flask import Flask, Blueprint

# Importación de Blueprints
from app.routes.health_routes import health_bp

app = Flask(__name__)

app.register_blueprint(health_bp)
