from sqlalchemy import BigInteger,Column,String,TIMESTAMP,ForeignKey,DOUBLE
from datetime import datetime,timezone
from sqlalchemy.orm import relationship

from models.base import Base
class InvoicesProduct(Base):
    __tablename__ = 'invoices_products'

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    qty = Column(DOUBLE, nullable=False)
    sale_price = Column(DOUBLE, nullable=False)

    user_id = Column(BigInteger, ForeignKey('users.id'), nullable=False)
    product_id = Column(BigInteger, ForeignKey('products.id'), nullable=False)
    invoice_id = Column(BigInteger, ForeignKey('invoices.id'), nullable=False)

    created_at = Column(TIMESTAMP, nullable=False, default=lambda: datetime.now(timezone.utc))
    updated_at = Column(TIMESTAMP, nullable=False, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))

    # Relationship
    users = relationship("User", back_populates="invoices_product")
    invoices = relationship("Invoice", back_populates="invoices_product")
    products = relationship("Product", back_populates="products_product")
