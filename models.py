from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime

from database import Base

from datetime import datetime


class Customer(Base):

    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100), nullable=False)

    email = Column(String(100), unique=True, nullable=False)

    phone = Column(String(20), nullable=False)

    address = Column(String(200))

    username = Column(String(100), unique=True, nullable=False)

    password_hash = Column(String(255), nullable=False)

    created_at = Column(DateTime, default=datetime.now)


class Account(Base):

    __tablename__ = "accounts"

    id = Column(Integer, primary_key=True, index=True)

    customer_id = Column(Integer, ForeignKey("customers.id"))

    account_number = Column(String(20), unique=True, nullable=False)

    account_type = Column(String(50))

    balance = Column(Float, default=0)

    status = Column(String(20), default="ACTIVE")

    created_at = Column(DateTime, default=datetime.now)


class Transaction(Base):

    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)

    account_id = Column(Integer, ForeignKey("accounts.id"))

    transaction_type = Column(String(50))

    amount = Column(Float)

    reference = Column(String(200))

    created_at = Column(DateTime, default=datetime.now)


class Beneficiary(Base):

    __tablename__ = "beneficiaries"

    id = Column(Integer, primary_key=True, index=True)

    customer_id = Column(Integer, ForeignKey("customers.id"))

    name = Column(String(100), nullable=False)

    account_number = Column(String(20), nullable=False)

    bank_name = Column(String(100))

    created_at = Column(DateTime, default=datetime.now)


class Transfer(Base):

    __tablename__ = "transfers"

    id = Column(Integer, primary_key=True, index=True)

    sender_account_id = Column(Integer, ForeignKey("accounts.id"))

    receiver_account_id = Column(Integer, ForeignKey("accounts.id"))

    amount = Column(Float)

    reference = Column(String(200))

    status = Column(String(20))

    created_at = Column(DateTime, default=datetime.now)