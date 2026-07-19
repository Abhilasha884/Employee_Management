from sqlalchemy.ext.declarative import declarative_base


from sqlalchemy import Column, Integer, String
Base=declarative_base()

class Employee(Base):
    __tablename__ = "employee"

    ID = Column(Integer, primary_key=True, index=True)
    Name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True)
    password = Column(String(255))
    Dept = Column(String(100))
    salary = Column(Integer)