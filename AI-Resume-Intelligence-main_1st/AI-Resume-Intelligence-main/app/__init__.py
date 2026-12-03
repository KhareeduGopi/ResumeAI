from flask import Flask

from flask_sqlalchemy import SQLAlchemy


db = SQLAlchemy()


def create_app():

    app = Flask(__name__)

    # Secret key for sessions
    app.config["SECRET_KEY"] = (
        "ai-resume-intelligence-secret-key"
    )

    # Database
    app.config["SQLALCHEMY_DATABASE_URI"] = (
        "sqlite:///resume_intelligence.db"
    )

    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # Initialize database
    db.init_app(app)

    # Import models
    from app.models.analysis import Analysis
    from app.models.user import User

    # Create database tables
    with app.app_context():

        db.create_all()

    # Register blueprint
    from app.routes import main

    app.register_blueprint(main)

    return app