from flask import Flask
from database import Base, engine
import models
from auth_routes import auth_bp
from customer_routes import customer_bp
from account_routes import account_bp
from deposit_routes import deposit_bp
from withdraw_routes import withdraw_bp
from transaction_routes import transaction_bp
from beneficiary_routes import beneficiary_bp
from transfer_routes import transfer_bp
from flask_jwt_extended import JWTManager
app = Flask(__name__)
app.config["JWT_SECRET_KEY"] = "123456"
jwt = JWTManager(app)
Base.metadata.create_all(bind=engine)
app.register_blueprint(auth_bp)
app.register_blueprint(customer_bp)
app.register_blueprint(account_bp)
app.register_blueprint(deposit_bp)
app.register_blueprint(withdraw_bp)
app.register_blueprint(transaction_bp)
app.register_blueprint(beneficiary_bp)
app.register_blueprint(transfer_bp)
if __name__ == "__main__":
    app.run(port=3000, debug=True)