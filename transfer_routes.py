from flask import Blueprint, request, jsonify

from database import SessionLocal

from models import Account, Transaction, Transfer

from flask_jwt_extended import jwt_required


transfer_bp = Blueprint("transfer", __name__)


@transfer_bp.route("/transfer", methods=["POST"])
@jwt_required()
def transfer_money():

    data = request.get_json()

    session = SessionLocal()

    try:

        from_account = session.query(Account).filter(
            Account.account_number == data["from_account"]
        ).first()

        if from_account is None:

            session.rollback()

            session.close()

            return jsonify({
                "message": "Sender account not found"
            }), 404

        to_account = session.query(Account).filter(
            Account.account_number == data["to_account"]
        ).first()

        if to_account is None:

            session.rollback()

            session.close()

            return jsonify({
                "message": "Receiver account not found"
            }), 404

        if from_account.id == to_account.id:

            session.rollback()

            session.close()

            return jsonify({
                "message": "Sender and receiver cannot be same"
            }), 400

        if from_account.status != "ACTIVE":

            session.rollback()

            session.close()

            return jsonify({
                "message": "Sender account is not active"
            }), 400

        if to_account.status != "ACTIVE":

            session.rollback()

            session.close()

            return jsonify({
                "message": "Receiver account is not active"
            }), 400

        amount = data["amount"]

        if amount <= 0:

            session.rollback()

            session.close()

            return jsonify({
                "message": "Amount must be greater than 0"
            }), 400

        if from_account.balance < amount:

            session.rollback()

            session.close()

            return jsonify({
                "message": "Insufficient balance"
            }), 400

        from_account.balance = from_account.balance - amount

        to_account.balance = to_account.balance + amount

        sender_transaction = Transaction(

            account_id=from_account.id,

            transaction_type="transfer",

            amount=amount,

            reference="Money transferred"

        )

        receiver_transaction = Transaction(

            account_id=to_account.id,

            transaction_type="transfer",

            amount=amount,

            reference="Money received"

        )

        transfer = Transfer(

            sender_account_id=from_account.id,

            receiver_account_id=to_account.id,

            amount=amount,

            reference="Account transfer",

            status="SUCCESS"

        )

        session.add(sender_transaction)

        session.add(receiver_transaction)

        session.add(transfer)

        session.commit()

        sender_balance = from_account.balance

        receiver_balance = to_account.balance

        session.close()

        return jsonify({

            "message": "Money transferred successfully",

            "amount": amount,

            "sender_balance": sender_balance,

            "receiver_balance": receiver_balance

        })

    except Exception as e:

        session.rollback()

        session.close()

        return jsonify({

            "message": "Transfer failed",

            "error": str(e)

        }), 500