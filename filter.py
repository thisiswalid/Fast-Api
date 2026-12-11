from fastapi import FastAPI
from sqlalchemy import Column, String, Integer, Numeric, Text, select
from sqlalchemy.orm import declarative_base
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlalchemy.dialects.postgresql import TSVECTOR

app = FastAPI()

#Database connection
engine = create_async_engine('postgresql+asyncpg://postgres:walid123@localhost:5432/my_first_database')
DBSession = async_sessionmaker(bind=engine, expire_on_commit=False)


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
    search_vector = Column(TSVECTOR)

@app.get("/product/{price}")
async def get_product(price: float):
    async with DBSession() as session:
        # query = select(UserDB).where(UserDB.price == price)
        # query = select(UserDB).where(UserDB.price >= price)
        query = select(UserDB).where(UserDB.price <= price)
        data = await session.execute(query)
        return data.scalars().all()

#name search
@app.get("/product_search/{keyword}")
async def get_product_search(keyword: str):
    async with DBSession() as session:
        query = select(UserDB).where(UserDB.name.ilike(f"%{keyword}%"))
        data = await session.execute(query)
        return data.scalars().all()


@app.get("/product_in_not_id")
async def product():
    async with DBSession() as session:
        # query = select(UserDB).where(UserDB.id.in_([22,23,24,25]))
        query = select(UserDB).where(UserDB.id.not_in([22, 23, 24, 25]))
        data = await session.execute(query)
        return data.scalars().all()


#products in range
@app.get("/product_in_range")
async def product(min_price: float, max_price: float):
    async with DBSession() as session:
        qery = select(UserDB).where(UserDB.price.between(min_price, max_price))
        data = await session.execute(qery)
        return data.scalars().all()