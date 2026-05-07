"""Flask application factory."""
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

db = SQLAlchemy()
login_manager = LoginManager()


@login_manager.user_loader
def load_user(user_id):
    from app.models import Student
    return Student.query.get(int(user_id))


def create_app(config_class=None):
    app = Flask(__name__)
    app.config.from_object(config_class or 'config.Config')
    
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Please log in to access this page.'
    
    from app.routes import auth, dashboard
    app.register_blueprint(auth.bp, url_prefix='/')
    app.register_blueprint(dashboard.bp, url_prefix='/dashboard')
    
    with app.app_context():
        db.create_all()
    
    return app
