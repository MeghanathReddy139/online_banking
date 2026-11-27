from flask import Blueprint, request, jsonify

from database import SessionLocal

from models import Transaction

from flask_jwt_extended import jwt_required


transaction_bp = Blueprint("transaction", __name__)


@transaction_bp.route("/transactions", methods=["GET"])
@jwt_required()
def get_transactions():

    session = SessionLocal()

    transaction_type = request.args.get("type")

    if transaction_type:

        transactions = session.query(Transaction).filter(
            Transaction.transaction_type == transaction_type
        ).all()

    else:

        transactions = session.query(Transaction).all()

    result = []

    for transaction in transactions:

        result.append({

            "transaction_id": transaction.id,

            "account_id": transaction.account_id,

            "type": transaction.transaction_type,

            "amount": transaction.amount,

            "reference": transaction.reference,

            "timestamp": str(transaction.created_at)

        })

    session.close()

    return jsonify(result)


@transaction_bp.route("/transactions/<int:id>", methods=["GET"])
@jwt_required()
def get_transaction(id):

    session = SessionLocal()

    transaction = session.query(Transaction).filter(
        Transaction.id == id
    ).first()

    if transaction is None:

        session.close()

        return jsonify({"message": "Transaction not found"}), 404

    result = {

        "transaction_id": transaction.id,

        "account_id": transaction.account_id,

        "type": transaction.transaction_type,

        "amount": transaction.amount,

        "reference": transaction.reference,

        "timestamp": str(transaction.created_at)

    }

    session.close()

    return jsonify(result)


@transaction_bp.route(
    "/accounts/<int:account_id>/transactions",
    methods=["GET"]
)
@jwt_required()
def get_account_transactions(account_id):

    session = SessionLocal()

    transactions = session.query(Transaction).filter(
        Transaction.account_id == account_id
    ).all()

    result = []

    for transaction in transactions:

        result.append({

            "transaction_id": transaction.id,

            "type": transaction.transaction_type,

            "amount": transaction.amount,

            "reference": transaction.reference,

            "timestamp": str(transaction.created_at)

        })

    session.close()

    return jsonify(result)