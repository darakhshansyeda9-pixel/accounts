"""Account routes"""
from flask import jsonify, request, url_for
from service import app, db
from service.models import Account


@app.route("/accounts", methods=["POST"])
def create_accounts():
    """Create an Account"""
    if not request.is_json:
        return jsonify(error="Content-Type must be application/json"), 415
    account = Account()
    try:
        account.deserialize(request.get_json())
    except ValueError as error:
        return jsonify(error=str(error)), 400
    db.session.add(account)
    db.session.commit()
    location = url_for("get_accounts", account_id=account.id, _external=True)
    return jsonify(account.serialize()), 201, {"Location": location}


@app.route("/accounts", methods=["GET"])
def list_accounts():
    """List all Accounts"""
    return jsonify([a.serialize() for a in Account.query.all()]), 200


@app.route("/accounts/<int:account_id>", methods=["GET"])
def get_accounts(account_id):
    """Read an Account"""
    account = db.session.get(Account, account_id)
    if not account:
        return jsonify(error="Account not found"), 404
    return jsonify(account.serialize()), 200


@app.route("/accounts/<int:account_id>", methods=["PUT"])
def update_accounts(account_id):
    """Update an Account"""
    account = db.session.get(Account, account_id)
    if not account:
        return jsonify(error="Account not found"), 404
    try:
        account.deserialize(request.get_json())
    except ValueError as error:
        return jsonify(error=str(error)), 400
    db.session.commit()
    return jsonify(account.serialize()), 200


@app.route("/accounts/<int:account_id>", methods=["DELETE"])
def delete_accounts(account_id):
    """Delete an Account"""
    account = db.session.get(Account, account_id)
    if account:
        db.session.delete(account)
        db.session.commit()
    return "", 204


@app.route("/")
def index():
    """Root URL"""
    return jsonify(name="Account REST API Service", version="1.0"), 200
