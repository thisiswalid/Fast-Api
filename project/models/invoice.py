from sqlalchemy import BigInteger,Column,String,TIMESTAMP,ForeignKey,DOUBLE
from datetime import datetime,timezone
from sqlalchemy.orm import relationship

from models.base import Base
class Invoice(Base):
    __tablename__ = 'invoices'

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    total = Column(DOUBLE, nullable=False)
    discount = Column(DOUBLE, nullable=False)
    vat = Column(DOUBLE, nullable=False)
    payable = Column(DOUBLE, nullable=False)

    user_id = Column(BigInteger, ForeignKey('users.id'), nullable=False)
    customer_id = Column(BigInteger, ForeignKey('customers.id'), nullable=False)

    created_at = Column(TIMESTAMP, nullable=False, default=lambda: datetime.now(timezone.utc))
    updated_at = Column(TIMESTAMP, nullable=False, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))

    # Relationship
    users = relationship("User", back_populates="invoice")
    customers = relationship("Customer", back_populates="invoice")
    invoices_products = relationship("InvoiceProduct", back_populates="invoice")