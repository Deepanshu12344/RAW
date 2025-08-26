from flask import Flask, jsonify
from config import Config
from extensions import db, bcrypt

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize extensions
    db.init_app(app)
    bcrypt.init_app(app)

    # Register blueprints
    from routes.Auth import auth_bp
    app.register_blueprint(auth_bp, url_prefix="/auth")

    # Import models after db is ready
    with app.app_context():
        from models import User, Product
        db.create_all()

    # Health check
    @app.route('/health', methods=["GET"])
    def health():
        return jsonify({"status": "Server is running good"}), 200

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
