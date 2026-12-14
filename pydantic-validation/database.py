from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine


#Database connection
engine = create_async_engine('postgresql+asyncpg://postgres:walid123@localhost:5432/my_first_database')
DBSession = async_sessionmaker(bind=engine, expire_on_commit=False)