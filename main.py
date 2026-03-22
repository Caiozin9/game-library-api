from fastapi import FastAPI
from database import engine
import models
from routes import games

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(games.router)

@app.get("/")
def root():
    return {"message": "Game Library API (it´s a test for the moment)"}