from flask import Blueprint, request, jsonify

from database import SessionLocal

from models import Account, Transaction

from flask_jwt_extended import jwt_required


deposit_bp = Blueprint("deposit", __name__)


@deposit_bp.route(
    "/accounts/<int:account_id>/deposit",
    methods=["POST"]
)
@jwt_required()
def deposit_money(account_id):

    data = request.get_json()

    session = SessionLocal()

    account = session.query(Account).filter(
        Account.id == account_id
    ).first()

    if account is None:

        session.close()

        return jsonify({"message": "Account not found"}), 404

    if account.status != "ACTIVE":

        session.close()

        return jsonify({"message": "Account is not active"}), 400

    amount = data["amount"]

    if amount <= 0:

        session.close()

        return jsonify({"message": "Amount must be greater than 0"}), 400

    account.balance = account.balance + amount

    transaction = Transaction(

        account_id=account.id,

        transaction_type="deposit",

        amount=amount,

        reference="Cash deposit"

    )

    session.add(transaction)

    session.commit()

    new_balance = account.balance

    session.close()

    return jsonify({

        "message": "Deposit successful",

        "amount": amount,

        "balance": new_balance

    })