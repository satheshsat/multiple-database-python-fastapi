from sqlalchemy import Column, Integer, String
from database import Base

class MySQLItem(Base):
    __tablename__ = "mysql_items"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), index=True)
    description = Column(String(255), index=True)

class PostgresItem(Base):
    __tablename__ = "postgres_items"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), index=True)
    description = Column(String(255), index=True)
