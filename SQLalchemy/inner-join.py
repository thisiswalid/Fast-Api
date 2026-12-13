from fastapi import FastAPI
from sqlalchemy import Column, String, Integer, func, select, DateTime, cast, Numeric, BigInteger, ForeignKey
from sqlalchemy.orm import declarative_base, relationship
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from  datetime import datetime
app = FastAPI()

#Database connection
engine = create_async_engine('postgresql+asyncpg://postgres:walid123@localhost:5432/project_1')
DBSession = async_sessionmaker(bind=engine, expire_on_commit=False)


#Database Table Model
DBModel = declarative_base()
class ProductsDB(DBModel):
    __tablename__ = "products"
    id = Column(BigInteger, primary_key=True)
    name = Column(String)
    price = Column(String)
    unit = Column(String)
    img_url = Column(String)
    user_id = Column(BigInteger, ForeignKey("users.id"))
    category_id = Column(BigInteger, ForeignKey("categories.id"))
    created_at = Column(DateTime)
    updated_at = Column(DateTime)
    #Relationship
    category = relationship("CategoriesDB", back_populates="products")



class CategoriesDB(DBModel):
    __tablename__ = "categories"
    id = Column(BigInteger, primary_key=True)
    name = Column(String)
    user_id = Column(BigInteger, ForeignKey("users.id"))
    created_at = Column(DateTime)
    updated_at = Column(DateTime)
    #Relationship
    products = relationship("ProductsDB", back_populates="category")


@app.get("/inner-join")
async def inner_join():
    async with DBSession() as session:
        query = (select(
            ProductsDB.name.label('Product_name'),
            CategoriesDB.name.label('Category_name'),
            ProductsDB.price.label('Product_price'),
            ProductsDB.unit.label('Product_unit')
            ).join(CategoriesDB, ProductsDB.category_id == CategoriesDB.id)  # 1st j table theke product dhorbo oita hbe main table er por j table er sathe join dibo oi table er nam join er por likhte hbe
        )
        data = await session.execute(query)
        rows = data.mappings().all()
        return [ dict(row)  for row in rows]



#another way
@app.get("/inner-join-2")
async def inner_join_2():
    async with DBSession() as session:
        query = select(ProductsDB, CategoriesDB).join(ProductsDB.category)

        data = await session.execute(query)
        rows = data.all()

        return [
            {
                "product_name": p.name,
                "category_name": c.name,
                "price": p.price,
                "unit": p.unit
            }
            for p, c in rows
        ]


# Left join
@app.get("/left-join")
async def left_join():
    async with DBSession() as session:
        query = select(ProductsDB, CategoriesDB).outerjoin(ProductsDB.category) # left join e outerjoin nam karon left join er full name left outer join

        data = await session.execute(query)
        rows = data.all()

        return [
            {
                "product_name": p.name,
                "category_name": c.name if c else None,
                "price": p.price,
                "unit": p.unit
            }
            for p, c in rows
        ]

@app.get("/left-join_")
async def left_join_():
    async with DBSession() as session:
        query = select(CategoriesDB, ProductsDB).outerjoin(CategoriesDB.products)

        data = await session.execute(query)
        rows = data.all()

        return [
            {

                "product": {
                    p.name,
                    p.price,
                    p.unit
                } if p else None,

                "category": {
                    c.name
                }
            }


            for c, p in rows
        ]