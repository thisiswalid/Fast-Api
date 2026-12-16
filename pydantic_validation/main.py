from database import DBSession, engine
from schema import Validaion
from model import UserDB
from fastapi import  FastAPI
app = FastAPI()

@app.post("/insert")
async def insert(data: Validaion):
    try:
        async with DBSession() as session:
            query = UserDB(**data.model_dump())
            session.add(query)
            await session.commit()
            await session.refresh(query)
            return {"id": query.id, "name": query.name}
    except Exception as e:
        return {"error": str(e)}
