"""Application entry point."""
import os

# Ensure instance directory exists for SQLite
os.makedirs(os.path.join(os.path.dirname(__file__), 'instance'), exist_ok=True)

from app import create_app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True, port=5000)
