from date_formating import UserDB
from date_formating import DBSession
from sqlalchemy import select, text

from fastapi import FastAPI
app = FastAPI()

@app.get("/row-product")
async def get_row_product():
    async with DBSession() as session:
        query = text("select * from products order by id desc")
        products = await session.execute(query)
        return products.mappings().all()
