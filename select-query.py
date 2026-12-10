from fastapi import FastAPI
from sqlalchemy import select
from sqlalchemy import Column, String, Integer, Select, DateTime, Numeric, Text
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

    @app.get("/product/{id}")
    async def get_product(id: int):
        async with DBSession() as session:
            query = select(UserDB).where(UserDB.id == id)
            data = await session.execute(query)
            result = data.scalars().first()
            return result

@app.get("/products")
async def get_all_products():
    async with DBSession() as session:
        query = select(UserDB).order_by(UserDB.id.desc())
        data = await session.execute(query)
        result = data.scalars().all()
        return result