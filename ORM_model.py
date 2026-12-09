import enum
from datetime import datetime
from sqlalchemy import Enum,Column, Integer, String, Numeric, DateTime, ForeignKey, Boolean, Float, Text
from sqlalchemy.orm import declarative_base

DBModel = declarative_base()

class UserRole(enum.Enum):
    admin = "admin"
    user = "user"
    manager = "manager"

class ItemDB(DBModel):
    # Table Name
    __tablename__ = "items"

    # Basic Primary Key
    id = Column(Integer, primary_key=True, index=True)

    # String with default + nullable control
    firstname = Column(String(100), nullable=False, default="Default Value")

    # Last name (optional, null hote pare)
    lastname = Column(String(100), nullable=True)

    # Price: 10 digit total, 2 digit doshomik er por (jemon 99999999.99)
    price = Column(Numeric(10, 2), nullable=False, default=0.00)

    # Unique constraint
    email = Column(String(100),unique=True, nullable=False)

    # Mobile number search optimized
    mobile = Column(String(20), nullable=False, index=True)

    # Boolean with default
    is_active = Column(Boolean, default=False)

    # Password String Must habe
    password = Column(String(500), nullable=False)

    # OTP (String but can validate in app)
    otp = Column(String(6), nullable=True)

    # DateTime with auto insert
    created_at = Column(DateTime, default=datetime.now(), nullable=False)

    # Row update timestamp
    updated_at = Column(DateTime, default=datetime.now(), onupdate=datetime.now(), nullable=False)

    #Float
    balance = Column(Float, default=0.00)

    # Large text(bio, description)
    bio = Column(Text, nullable=True)

    # Foreign Key: users table er id er sathe link
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    # Enum (controlled values)
    role = Column(Enum(UserRole), default=UserRole.user)

    # Numeric value
    money = Column(Numeric(10, 2), nullable=False, default=0.00)

