from pydantic import BaseModel
from typing import Optional

class GameCreate(BaseModel):
    name: str
    genre: str
    platform: str
    year: Optional[int] = None
    rating: Optional[float] = None
    status: Optional[str] = "want to play"

class GameResponse(GameCreate):
    id: int

    class Config:
        from_attributes = True