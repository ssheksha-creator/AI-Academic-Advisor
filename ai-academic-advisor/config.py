"""Application configuration."""
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        'DATABASE_URL',
        f'sqlite:///{os.path.join(BASE_DIR, "instance", "academic_advisor.db")}'
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    DEFAULT_PASSWORD_SUFFIX = '#123'
