from flask import Flask

# Importación de Blueprints
from app.routes.health_routes import health_bp
from app.routes.cancha_routes import canchas_bp

app = Flask(__name__)

app.register_blueprint(health_bp)
app.register_blueprint(canchas_bp)