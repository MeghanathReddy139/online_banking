from flask import Blueprint, request, jsonify

from database import SessionLocal

from models import Beneficiary

from flask_jwt_extended import jwt_required, get_jwt_identity


beneficiary_bp = Blueprint("beneficiary", __name__)


@beneficiary_bp.route("/beneficiaries", methods=["POST"])
@jwt_required()
def add_beneficiary():

    data = request.get_json()

    customer_id = int(get_jwt_identity())

    session = SessionLocal()

    beneficiary = Beneficiary(

        customer_id=customer_id,

        name=data["name"],

        account_number=data["account_number"],

        bank_name=data["bank_name"]

    )

    session.add(beneficiary)

    session.commit()

    session.close()

    return jsonify({"message": "Beneficiary added successfully"}), 201


@beneficiary_bp.route("/beneficiaries", methods=["GET"])
@jwt_required()
def get_beneficiaries():

    customer_id = int(get_jwt_identity())

    session = SessionLocal()

    beneficiaries = session.query(Beneficiary).filter(
        Beneficiary.customer_id == customer_id
    ).all()

    result = []

    for beneficiary in beneficiaries:

        result.append({

            "id": beneficiary.id,

            "name": beneficiary.name,

            "account_number": beneficiary.account_number,

            "bank_name": beneficiary.bank_name,

            "created_at": str(beneficiary.created_at)

        })

    session.close()

    return jsonify(result)


@beneficiary_bp.route("/beneficiaries/<int:id>", methods=["GET"])
@jwt_required()
def get_beneficiary(id):

    session = SessionLocal()

    beneficiary = session.query(Beneficiary).filter(
        Beneficiary.id == id
    ).first()

    if beneficiary is None:

        session.close()

        return jsonify({"message": "Beneficiary not found"}), 404

    result = {

        "id": beneficiary.id,

        "name": beneficiary.name,

        "account_number": beneficiary.account_number,

        "bank_name": beneficiary.bank_name,

        "created_at": str(beneficiary.created_at)

    }

    session.close()

    return jsonify(result)


@beneficiary_bp.route("/beneficiaries/<int:id>", methods=["PUT"])
@jwt_required()
def update_beneficiary(id):

    data = request.get_json()

    session = SessionLocal()

    beneficiary = session.query(Beneficiary).filter(
        Beneficiary.id == id
    ).first()

    if beneficiary is None:

        session.close()

        return jsonify({"message": "Beneficiary not found"}), 404

    beneficiary.name = data["name"]

    beneficiary.account_number = data["account_number"]

    beneficiary.bank_name = data["bank_name"]

    session.commit()

    session.close()

    return jsonify({"message": "Beneficiary updated successfully"})


@beneficiary_bp.route("/beneficiaries/<int:id>", methods=["DELETE"])
@jwt_required()
def delete_beneficiary(id):

    session = SessionLocal()

    beneficiary = session.query(Beneficiary).filter(
        Beneficiary.id == id
    ).first()

    if beneficiary is None:

        session.close()

        return jsonify({"message": "Beneficiary not found"}), 404

    session.delete(beneficiary)

    session.commit()

    session.close()

    return jsonify({"message": "Beneficiary deleted successfully"})