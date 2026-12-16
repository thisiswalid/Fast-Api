from pydantic_validation.database import DBSession
from fastapi import FastAPI, HTTPException
from sqlalchemy import text

app = FastAPI()


@app.get("/orders")
async def get_orders():
    async with DBSession() as session:
        query = text("select * from order_details order by order_id")
        data  =   await session.execute(query)
        return [ dict(row) for row in data.mappings().all()]


@app.get("/orders/{order_id}")
async def get_order(order_id: int):
    async with DBSession() as session:
        query = text("select * from get_order_details(:order_id)")
        data = await session.execute(query, {"order_id": order_id})
        order = data.mappings().first()
        if order is None:
            raise HTTPException(status_code=404, detail="Order not found")
        return dict(order)

# unsold_products
@app.get("/unsold_products")
async def get_unsold_products():
    async with DBSession() as session:
        query = text("select * from unsold_products")
        data = await session.execute(query)
        return [ dict(row) for row in data.mappings().all()]