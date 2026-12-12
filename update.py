from pydantic import BaseModel
from sqlalchemy.orm import session

from date_formating import UserDB
from date_formating import DBSession
from sqlalchemy import select, text, update
from typing import List

from fastapi import FastAPI
app = FastAPI()

class ProductUpdate(BaseModel):
    id: int
    name: str
    price: str
    unit: str
    img_url: str

@app.patch("/update")
async def update_product(product: ProductUpdate):
    async with DBSession() as session:
        query = update(UserDB).where(UserDB.id == product.id).values(
            name=product.name,
            price=product.price,
            unit=product.unit,
            img_url=product.img_url
        )
        data = await session.execute(query)
        await session.commit()
        return {"message": "Product updated successfully"}

@app.post("/update_bulk_product/")
async def update_bulk_product(product: List[ProductUpdate]):
    async with DBSession() as session:
        for item in product:
            query = update(UserDB).where(UserDB.id == item.id).values(
                name=item.name,
                price=item.price,
                unit= item.unit,
                img_url= item.img_url
            )

            await session.execute(query)
        await session.commit()
        return {"message": "Product updated successfully"}

