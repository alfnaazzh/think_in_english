from fastapi import FastAPI, HTTPException
from vocabulary import vocabulary
from idioms import idioms

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to Think In English"}

@app.get("/vocabulary/{word}")
def get_word(word: str):
    word = word.strip().lower()

    if word not in vocabulary:
        raise HTTPException(
            status_code=404,
            detail="Vocabulary not found"
        )

    return {
        "word": word,
        "meaning": vocabulary[word]
    }


@app.get("/idioms/{idiom}")
def get_idiom(idiom: str):
    idiom = idiom.strip().lower()

    if idiom not in idioms:
        raise HTTPException(
            status_code=404,
            detail="Idiom not found"
        )

    return {
        "idiom": idiom,
        "meaning": idioms[idiom]
    }