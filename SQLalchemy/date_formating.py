from fastapi import FastAPI
from sqlalchemy import Column, String, Integer, func, select, DateTime, cast, Numeric
from sqlalchemy.orm import declarative_base
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from  datetime import datetime
app = FastAPI()

#Database connection
engine = create_async_engine('postgresql+asyncpg://postgres:walid123@localhost:5432/project_1')
DBSession = async_sessionmaker(bind=engine, expire_on_commit=False)


#Database Table Model
DBModel = declarative_base()
class UserDB(DBModel):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    price = Column(String)
    unit = Column(String)
    img_url = Column(String)
    user_id = Column(Integer)
    category_id = Column(Integer)
    created_at = Column(DateTime)
    updated_at = Column(DateTime)


#date filter
@app.post("/date_filter")
async def date_filter(date_string: str):
    async with DBSession() as session:
        date_obj = datetime.strptime(date_string, "%Y-%m-%d")
        # query = select(UserDB).where(UserDB.created_at <= date_obj)
        query = select(UserDB).where(UserDB.created_at >= date_obj)
        data = await session.execute(query)
        return data.scalars().all()

#aggregation
@app.get("/products-stats")
async def get_stats():
    async with DBSession() as session:
        query = select(
            func.count(UserDB.id),
            func.avg(cast(UserDB.price, Numeric)),
            func.max(cast(UserDB.price, Numeric)),
            func.min(cast(UserDB.price, Numeric)),
            func.sum(cast(UserDB.price, Numeric)),
        )
        data = await session.execute(query)
        row = data.one()
        return {
            "count": row[0],
            "avg": row[1],
            "max": row[2],
            "min": row[3],
            "sum": row[4],
        }