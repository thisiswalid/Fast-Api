from filter import UserDB , DBSession
from sqlalchemy import select, and_,or_,not_, cast,  Numeric
from fastapi import FastAPI
app = FastAPI()

#and
@app.get("/product_and")
async def product_and():
    async with DBSession() as session:
        query = select(UserDB).where(
            and_(
                cast(UserDB.price, Numeric) > 30000,
                cast(UserDB.price, Numeric) < 50000,
            )
        )
        data = await session.execute(query)
        return data.scalars().all()

#or
@app.get("/product_or")
async def product_or():
    async with DBSession() as session:
        query = select(UserDB).where(
            or_(
                cast(UserDB.price, Numeric) > 30000,
                cast(UserDB.price, Numeric) < 50000,
            )
        )
        data = await session.execute(query)
        return data.scalars().all()

#not
@app.get("/product_not")
async def product_not():
    async with DBSession() as session:
        query = select(UserDB).where(
            not_(
                and_(
                    cast(UserDB.price, Numeric) > 30000,
                    cast(UserDB.price, Numeric) < 50000,
                )
            )
        )
        data = await session.execute(query)
        return data.scalars().all()


#none
@app.get("/product_none")
async def product_none():
    async with DBSession() as session:
        query = select(UserDB).where(
            cast(UserDB.price, Numeric).is_(None)
        )
        data = await session.execute(query)
        return data.scalars().all()


#not none
@app.get("/product_not_none")
async def product_not_none():
    async with DBSession() as session:
        query = select(UserDB).where(
            cast(UserDB.price, Numeric).isnot(None)
        )
        data = await session.execute(query)
        return data.scalars().all()