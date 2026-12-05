"""Accounts service package"""
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///accounts.db"
db = SQLAlchemy(app)

# pylint: disable=wrong-import-position
from service import models, routes  # noqa: E402,F401

with app.app_context():
    db.create_all()
