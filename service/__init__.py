"""Accounts service package"""
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_talisman import Talisman
from flask_cors import CORS

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///accounts.db"
db = SQLAlchemy(app)

# Security headers (HTTPS redirect is off for local development)
talisman = Talisman(app, force_https=False)
# CORS policy: allow requests from any origin
CORS(app)

# pylint: disable=wrong-import-position
from service import models, routes  # noqa: E402,F401

with app.app_context():
    db.create_all()
