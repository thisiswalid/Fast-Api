from fastapi import FastAPI
from sqlalchemy import Column, String, Integer, Select
from sqlalchemy.orm import declarative_base
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from pydantic import BaseModel
from typing import List
app = FastAPI()


#Database connection
engine = create_async_engine('postgresql+asyncpg://postgres:walid123@localhost:5432/project_1')
DBSession = async_sessionmaker(bind=engine, expire_on_commit=False)
Base = declarative_base()

class UserCreate(BaseModel):
    firstname: str
    lastname: str
    email: str
    password: str
    mobile: str
    otp: str



#Database Table Model
DBModel = declarative_base()
class UserDB(DBModel):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    firstname = Column(String)
    lastname = Column(String)
    email = Column(String)
    mobile = Column(String)
    password = Column("pass", String)
    otp = Column(String)

@app.post("/create_user")
async def create_user(data: UserCreate):
    try:
        async with DBSession() as session:
            user = UserDB(**data.model_dump()) # step 1
            session.add(user) # add()
            await session.commit()
            await session.refresh(user) #refresh
            return {"ID": user.id }
    except Exception as e:
        return {"error":str(e)}


# onk gula data insert
@app.post("/create_bulk_user")
async def create_bulk_user(data: List[UserCreate]):
    try:
        async with DBSession() as session:
            users = [UserDB(**eachUser.model_dump()) for eachUser in data]
            session.add_all(users)
            await session.commit()
            for eachUser in users:
                await session.refresh(eachUser)
            return {"msg": "create_bulk_user" }

    except Exception as e:
        return {"error":str(e)}