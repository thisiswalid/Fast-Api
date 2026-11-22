from sqlalchemy import BigInteger,Column,String,TIMESTAMP,ForeignKey,DOUBLE
from datetime import datetime,timezone
from sqlalchemy.orm import relationship

from models.base import Base
class Product(Base):
    __tablename__ = "products"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False)
    price = Column(DOUBLE, nullable=False)
    unit = Column(String, nullable=False)
    img_url = Column(String, nullable=False)

    user_id = Column(BigInteger, ForeignKey('users.id'), nullable=False)
    category_id = Column(BigInteger, ForeignKey('categories.id'), nullable=False)

    created_at = Column(TIMESTAMP, nullable=False, default=lambda: datetime.now(timezone.utc))
    updated_at = Column(TIMESTAMP, nullable=False, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))

    # Relationship
    users = relationship("User", back_populates="product")
    categories = relationship("Category", back_populates="product")
    invoices_products = relationship("InvoiceProduct", back_populates="product")