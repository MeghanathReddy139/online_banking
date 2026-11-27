from flask import Blueprint, request, jsonify

from database import SessionLocal

from models import Account, Customer

from flask_jwt_extended import jwt_required, get_jwt_identity

import random


account_bp = Blueprint("account", __name__)


@account_bp.route("/accounts", methods=["POST"])
@jwt_required()
def add_account():

    data = request.get_json()

    session = SessionLocal()

    customer = session.query(Customer).filter(
        Customer.id == int(get_jwt_identity())
    ).first()

    if customer is None:

        session.close()

        return jsonify({"message": "Customer not found"}), 404

    account_number = str(random.randint(100000000000, 999999999999))

    account = Account(

        customer_id=customer.id,

        account_number=account_number,

        account_type=data["account_type"],

        balance=0,

        status="ACTIVE"

    )

    session.add(account)

    session.commit()

    session.close()

    return jsonify({

        "message": "Account created successfully",

        "account_number": account_number

    }), 201


@account_bp.route("/accounts", methods=["GET"])
def get_accounts():

    session = SessionLocal()

    accounts = session.query(Account).all()

    result = []

    for account in accounts:

        result.append({

            "id": account.id,

            "customer_id": account.customer_id,

            "account_number": account.account_number,

            "account_type": account.account_type,

            "balance": account.balance,

            "status": account.status,

            "created_at": str(account.created_at)

        })

    session.close()

    return jsonify(result)


@account_bp.route("/accounts/<int:id>", methods=["GET"])
def get_account(id):

    session = SessionLocal()

    account = session.query(Account).filter(
        Account.id == id
    ).first()

    if account is None:

        session.close()

        return jsonify({"message": "Account not found"}), 404

    result = {

        "id": account.id,

        "customer_id": account.customer_id,

        "account_number": account.account_number,

        "account_type": account.account_type,

        "balance": account.balance,

        "status": account.status,

        "created_at": str(account.created_at)

    }

    session.close()

    return jsonify(result)


@account_bp.route("/my-accounts", methods=["GET"])
@jwt_required()
def my_accounts():

    customer_id = int(get_jwt_identity())

    session = SessionLocal()

    accounts = session.query(Account).filter(
        Account.customer_id == customer_id
    ).all()

    result = []

    for account in accounts:

        result.append({

            "id": account.id,

            "account_number": account.account_number,

            "account_type": account.account_type,

            "balance": account.balance,

            "status": account.status,

            "created_at": str(account.created_at)

        })

    session.close()

    return jsonify(result)


@account_bp.route("/accounts/<int:id>/status", methods=["PUT"])
@jwt_required()
def update_account_status(id):

    data = request.get_json()

    session = SessionLocal()

    account = session.query(Account).filter(
        Account.id == id
    ).first()

    if account is None:

        session.close()

        return jsonify({"message": "Account not found"}), 404

    account.status = data["status"]

    session.commit()

    session.close()

    return jsonify({"message": "Account status updated successfully"})