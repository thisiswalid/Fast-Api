from fastapi import FastAPI
from sqlalchemy import Column, String, Integer, Date, DATETIME,select
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import declarative_base
app = FastAPI()

#Database connection
engine = create_async_engine("postgresql+asyncpg://postgres:walid123@localhost:5432/project_1")
DBsession = async_sessionmaker(bind=engine, expire_on_commit=False)



@app.get("/db_chek")
async def db_chek():
    try:
        conn = await engine.connect()
        await conn.close()
        return {"status": "connected"}
    except Exception as e:
        return {"status": "error", "message": str(e)}


# metadata = MetaData()
# # Table define
# users = Table(
#     "users",
#     metadata,
#     Column("id", Integer, primary_key=True),
#     Column("firstname", String),
#     Column("lastname", String),
#     Column("email", String),
#     Column("mobile", String),
#     Column("pass", String),
#     Column("otp", String),
# )

DBModel =declarative_base()
class User(DBModel):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    firstname = Column(String)
    lastname = Column(String)
    email = Column(String)
    mobile = Column(String)
    password = Column("pass",String)
    otp = Column(String)

    def fullname(self):
        return f"{self.firstname} {self.lastname}"


@app.get("/user_list")
async def user_list():
    async with DBsession() as session:
        result = await session.execute(select(User))
        data = result.scalars().all()
        return data

@app.post("/each_user")
async def each_user():
    async with DBsession() as session:
        result = await session.get(User,1)    #get -> 1 user
        return result.password

@app.post("/create_user")
async def create_user():
    async with DBsession() as session:
        user = User(firstname= "abc", lastname= "def", email= "", mobile= "123", password= "44", otp= "3939")
        session.add(user)
        await session.commit()
        return {"status": "created"}
