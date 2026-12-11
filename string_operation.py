from datetime import datetime

from filter import UserDB , DBSession
from sqlalchemy import select, and_,or_,not_, cast,  Numeric
from fastapi import FastAPI
app = FastAPI()

@app.get("/string_operation")
async def string_operation(keyword: str):
    async with DBSession() as session:
        # query = select(UserDB).where(UserDB.name.startswith(f"{keyword}"))
        # query = select(UserDB).where(UserDB.name.endswith(f"%{keyword}%"))
        # query = select(UserDB).where(UserDB.name.ilike(f"%{keyword}%"))
        query = select(UserDB).where(UserDB.name.contains(f"%{keyword}%"))
        data = await session.execute(query)
        return data.scalars().first()


