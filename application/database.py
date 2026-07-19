from sqlalchemy import create_engine
from sqlalchemy.orm import session,sessionmaker
from sqlalchemy.engine import URL


db_url = URL.create(
    drivername="mysql+pymysql",
    username="root",
    password="root@123",
    host="localhost",
    database="employee",
)

engine=create_engine(db_url)
session=sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


def get_db():
    db=session()
    try:
        yield db
    finally:
        db.close()