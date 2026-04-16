from flask import Flask
import logging
import os

def create_app():
    app = Flask(__name__)

    # Config dari environment
    app.config['ENV'] = os.getenv('FLASK_ENV', 'development')

    # Setup logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s [%(levelname)s] %(message)s'
    )

    # Register routes
    from app.routes import main
    app.register_blueprint(main)

    return app