from flask import Flask, jsonify
from flask_cors import CORS
from .database import engine, Base
from .auth_routes import auth_bp
from .post_routes import posts_bp
from .feedback_routes import feedback_bp
from .ai_routes import ai_bp

# Create all database tables on startup
Base.metadata.create_all(bind=engine)

def create_app():
    app = Flask(__name__)

    # Allow requests from the React dev server on any localhost port
    CORS(app, resources={r"/*": {"origins": ["http://localhost:5173",
                                               "http://localhost:5174",
                                               "http://localhost:5175",
                                               "http://localhost:5176",
                                               "http://127.0.0.1:5173",
                                               "http://127.0.0.1:5174",
                                               "http://127.0.0.1:5175",
                                               "http://127.0.0.1:5176"]}})

    # Register Blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(posts_bp)
    app.register_blueprint(feedback_bp)
    app.register_blueprint(ai_bp)

    @app.route('/')
    def read_root():
        return jsonify({
            "message": "Welcome to SignBridge AI API.",
            "version": "1.0.0",
            "endpoints": {
                "signup": "POST /signup",
                "login": "POST /login",
                "get_user": "GET /users/<user_id>",
                "update_user": "PUT /users/<user_id>",
                "forgot_password": "POST /forgot-password",
                "get_posts": "GET /posts/",
                "create_post": "POST /posts/",
                "delete_post": "DELETE /posts/<post_id>",
                "predict_sign": "POST /predict"
            }
        })

    return app
