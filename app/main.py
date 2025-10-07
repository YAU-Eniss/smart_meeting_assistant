from flask import Flask
from app.routes.upload_routes import upload_bp
from app.routes.result_routes import result_bp
from app.routes.stats_routes import stats_bp

def create_app():
    app = Flask(__name__)

    # Enregistrement des blueprints
    app.register_blueprint(upload_bp)
    app.register_blueprint(result_bp)
    app.register_blueprint(stats_bp)

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, port=5000)
