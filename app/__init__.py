import os
import random
from flask import Flask, render_template, render_template_string, request, redirect, url_for
from pymongo import MongoClient
from datetime import datetime

from flask import Flask


def create_app():
    app = Flask(__name__)
    app.secret_key = os.urandom(24)

    # Importar y registrar blueprints
    from .routes.index import chat_bp
    from .routes.auth import auth_bp
    from .routes.dashboard import dashboard_bp
    app.register_blueprint(chat_bp, urlprefix='/')
    app.register_blueprint(auth_bp, urlprefix='/auth')
    app.register_blueprint(dashboard_bp, urlprefix='/dashboard')
    return app



