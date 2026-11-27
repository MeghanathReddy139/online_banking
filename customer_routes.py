from flask import Blueprint, request, jsonify

from database import SessionLocal

from models import Customer

from werkzeug.security import generate_password_hash


customer_bp = Blueprint("customer", __name__)


@customer_bp.route("/customers", methods=["POST"])
def add_customer():

    data = request.get_json()

    session = SessionLocal()

    customer = Customer(

        name=data["name"],

        email=data["email"],

        phone=data["phone"],

        address=data["address"],

        username=data["username"],

        password_hash=generate_password_hash(data["password"])

    )

    session.add(customer)

    session.commit()

    session.close()

    return jsonify({"message": "Customer added successfully"}), 201


@customer_bp.route("/customers", methods=["GET"])
def get_customers():

    session = SessionLocal()

    customers = session.query(Customer).all()

    result = []

    for customer in customers:

        result.append({

            "id": customer.id,

            "name": customer.name,

            "email": customer.email,

            "phone": customer.phone,

            "address": customer.address,

            "username": customer.username

        })

    session.close()

    return jsonify(result)


@customer_bp.route("/customers/<int:id>", methods=["GET"])
def get_customer(id):

    session = SessionLocal()

    customer = session.query(Customer).filter(
        Customer.id == id
    ).first()

    if customer is None:

        session.close()

        return jsonify({"message": "Customer not found"}), 404

    result = {

        "id": customer.id,

        "name": customer.name,

        "email": customer.email,

        "phone": customer.phone,

        "address": customer.address,

        "username": customer.username

    }

    session.close()

    return jsonify(result)


@customer_bp.route("/customers/<int:id>", methods=["PUT"])
def update_customer(id):

    data = request.get_json()

    session = SessionLocal()

    customer = session.query(Customer).filter(
        Customer.id == id
    ).first()

    if customer is None:

        session.close()

        return jsonify({"message": "Customer id not found"}), 404

    customer.name = data["name"]

    customer.email = data["email"]

    customer.phone = data["phone"]

    customer.address = data["address"]

    customer.username = data["username"]

    session.commit()

    session.close()

    return jsonify({"message": "Customer updated successfully"})


@customer_bp.route("/customers/<int:id>", methods=["DELETE"])
def delete_customer(id):

    session = SessionLocal()

    customer = session.query(Customer).filter(
        Customer.id == id
    ).first()

    if customer is None:

        session.close()

        return jsonify({"message": "Customer not found"}), 404

    session.delete(customer)

    session.commit()

    session.close()

    return jsonify({"message": "Customer deleted successfully"})