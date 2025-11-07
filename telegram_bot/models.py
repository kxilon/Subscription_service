from sqlalchemy import Column, Integer, String, BigInteger

from db import Base

class CustomUser(Base):
    __tablename__ = "users_customuser"

    id = Column(Integer, primary_key=True)
    phone = Column(String)
    telegram_id = Column(BigInteger)