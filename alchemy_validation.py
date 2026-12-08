from fastapi import FastAPI
from sqlalchemy import Column,Integer,String, select

app = FastAPI()
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import declarative_base
from  pydantic import BaseModel
engine = create_async_engine('postgresql+asyncpg://postgres:walid123@localhost:5432/project_1')
db_session = async_sessionmaker(engine, expire_on_commit=False)


@app.get("/db_check")
async def db_check():
    try:
        conn = await engine.connect()
        await conn.close()
        return {"status": "connected"}
    except Exception as e:
        return {"status": "failed",
                "error": str(e)}


# Database Table Mode
DBModel = declarative_base()
class UserDb(DBModel):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    firstname = Column(String)
    lastname = Column(String)
    email = Column(String)
    password = Column("pass",String)
    otp = Column(String)
    mobile = Column(String)


# Pydantic Validation Model
class UserValidation(BaseModel):
    firstname:str
    lastname:str
    email:str
    password:str
    mobile:str
    otp:str

# DBModel(---Pydantic Validation Model---)
# 1. Validation 2. DB Model

@app.post("/usser_create")
async def usser_create(user: UserValidation):
    try:
        async with db_session() as session:
            result = UserDb(**user.model_dump())
            session.add(result)
            await session.commit()
            return {"status": "User created successfully"}
    except Exception as e:
        return {"status": "failed", "message": str(e)}
