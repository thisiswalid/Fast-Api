from fastapi import FastAPI
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy import Table, MetaData, Column, Integer, String,select

#Database connection
engine = create_async_engine("postgresql+asyncpg://postgres:walid123@localhost:5432/project_1")

app = FastAPI()

@app.get("/db_chek")
async def db_chek():
    try:
        conn = await engine.connect()
        await conn.close()
        return {"status": "connected"}
    except Exception as e:
        return {"status": "error", "message": str(e)}


metadata = MetaData()
# Table define
users = Table(
    "users",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("firstname", String),
    Column("lastname", String),
    Column("email", String),
    Column("mobile", String),
    Column("pass", String),
    Column("otp", String),
)

@app.get("/user_list")
async def user_list():
    conn = await engine.connect()
    result = await conn.execute(select(users))
    data = result.mappings().all()
    await conn.close()
    return data