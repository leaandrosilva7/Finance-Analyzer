from sqlalchemy import create_engine, Column, Integer,String, Date, Float
from .database import Base


# Aqui você está dizendo que essa classe é no modelo ORM, passar Base para ser herdado, faz com que se entenda que essa classe é ORM
class TransactionModel(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True)
    category = Column("category",String)
    description = Column("description",String)
    date = Column("date",Date)
    amount = Column("amount", Float)

