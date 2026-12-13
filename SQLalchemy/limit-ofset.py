from date_formating import UserDB
from date_formating import DBSession
from sqlalchemy import select, text

from fastapi import FastAPI
app = FastAPI()

@app.get("/offset")
async def get_offset():
    async with DBSession() as session:
        query = select(UserDB).offset(2).limit(1)
        data = await session.execute(query)
        return data.scalars().all()


