from sqlalchemy import Column, Integer, String, Float
from database import Base

class Game(Base):
    __tablename__ = "games"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    genre = Column(String, nullable=False)
    platform = Column(String, nullable=False)
    year = Column(Integer)
    rating = Column(Float)
    status = Column(String, default="want to play")