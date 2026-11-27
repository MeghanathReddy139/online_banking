from flask import Blueprint, request, jsonify

from database import SessionLocal

from models import Account, Transaction

from flask_jwt_extended import jwt_required


withdraw_bp = Blueprint("withdraw", __name__)


@withdraw_bp.route(
    "/accounts/<int:account_id>/withdraw",
    methods=["POST"]
)
@jwt_required()
def withdraw_money(account_id):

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

    if account.balance < amount:

        session.close()

        return jsonify({"message": "Insufficient balance"}), 400

    account.balance = account.balance - amount

    transaction = Transaction(

        account_id=account.id,

        transaction_type="withdrawal",

        amount=amount,

        reference="Cash withdrawal"

    )

    session.add(transaction)

    session.commit()

    new_balance = account.balance

    session.close()

    return jsonify({

        "message": "Withdrawal successful",

        "amount": amount,

        "balance": new_balance

    })