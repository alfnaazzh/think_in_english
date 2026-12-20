from fastapi import FastAPI
from vocabulary import vocabulary
from idioms import idioms

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to Think In English"}

@app.get("/vocabulary")
def get_vocabulary():
    return vocabulary

@app.get("/idioms")
def get_idioms():
    return idioms