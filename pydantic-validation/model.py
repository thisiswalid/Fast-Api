from sqlalchemy import Column, String, Integer, Numeric, Text
from sqlalchemy.orm import declarative_base,mapped_column
from sqlalchemy.dialects.postgresql import TSVECTOR
from sqlalchemy import Computed
from sqlalchemy.dialects.postgresql import TSVECTOR

#Database Table Model
DBModel = declarative_base()
class UserDB(DBModel):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    slug = Column(String)
    price = Column(Numeric)
    stock = Column(Integer)
    description = Column(Text)
