from sqlalchemy import Column, Integer, String
from connection.connect import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(50), nullable=False)
    email = Column(String(50), unique=True, index=True)
