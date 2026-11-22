from sqlalchemy import BigInteger,Column,String,TIMESTAMP,ForeignKey
from datetime import datetime,timezone
from sqlalchemy.orm import relationship

from models.base import Base
class Customer(Base):
    __tablename__= "customers"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False)
    mobile = Column(String, nullable=False)

    user_id = Column(BigInteger,ForeignKey('users.id'), nullable=False)

    created_at = Column(TIMESTAMP, nullable=False, default=lambda: datetime.now(timezone.utc))
    updated_at = Column(TIMESTAMP, nullable=False, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))


    #Relationship
    users = relationship("User", back_populates="customer")
    invoices= relationship("Invoice", back_populates="customer")