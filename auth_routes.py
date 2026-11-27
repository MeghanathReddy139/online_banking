from flask import Blueprint, request, jsonify
from database import SessionLocal
from models import Customer
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/register", methods=["POST"])
def register_customer():
    data = request.get_json()
    session = SessionLocal()
    existing_username = session.query(Customer).filter(
        Customer.username == data["username"]
    ).first()
    if existing_username is not None:
        session.close()
        return jsonify({"message": "Username already exists"}), 409
    existing_email = session.query(Customer).filter(
        Customer.email == data["email"]
    ).first()
    if existing_email is not None:
        session.close()
        return jsonify({"message": "Email already exists"}), 409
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
    return jsonify({"message": "Customer registered successfully"}), 201

@auth_bp.route("/login", methods=["POST"])
def login_customer():
    data = request.get_json()
    session = SessionLocal()
    customer = session.query(Customer).filter(
        Customer.username == data["username"]
    ).first()
    if customer is None:
        session.close()
        return jsonify({"message": "Invalid username or password"}), 401
    if not check_password_hash(customer.password_hash, data["password"]):
        session.close()
        return jsonify({"message": "Invalid username or password"}), 401
    access_token = create_access_token(identity=str(customer.id))
    session.close()
    return jsonify({"access_token": access_token})
@auth_bp.route("/profile", methods=["GET"])
@jwt_required()
def profile():
    customer_id = get_jwt_identity()
    session = SessionLocal()
    customer = session.query(Customer).filter(
        Customer.id == int(customer_id)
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