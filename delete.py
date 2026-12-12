from pydantic import BaseModel
from date_formating import UserDB
from date_formating import DBSession
from sqlalchemy import select, text, update, delete
from typing import List

from fastapi import FastAPI
app = FastAPI()

# Single Item Delete
@app.delete("/delete/{id}")
async def p_delete(id: int):
    async with DBSession() as session:
        query = delete(UserDB).where(UserDB.id == id)
        await session.execute(query)
        await session.commit()
        return {"message": "deleted successfully"}

class BulkDelete(BaseModel):
    ids: List[int]

# Bulk products delete
@app.delete("/bulk_delete")
async def p_bulk_delete(data: BulkDelete):
    async with DBSession() as session:
        query = delete(UserDB).where(UserDB.id.in_(data.ids))
        data = await session.execute(query)
        await session.commit()
        return {"message":f"{data.rowcount} deleted successfully"}