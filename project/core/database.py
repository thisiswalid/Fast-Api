from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models.base import Base

DATABASE_URL = "postgresql://postgres:pass@127.0.0.1:5432/project_1"

engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=True, bind=engine)




def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def create_tables():
    Base.metadata.create_all(engine)


#autocommit=False -----> Insert -----> commit()
#autocommit=True ------> Insert -----> X

#autoFlush=True
"""
NewData1
1.Insert
2.Select
final result= NewData1
"""

#autoFlush=False
"""
NewData1
1.Insert
2.Select
final result()
"""