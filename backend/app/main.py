from fastapi import FastAPI, HTTPException, Query
from app.data.vocabulary import vocabulary
from app.data.idioms import idioms

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to Think In English"}

@app.get("/vocabulary")
def get_vocabulary(
    search: str = "",
    limit: int | None = Query(default=None, ge=1, le=100)
):
    search = search.strip().lower()
    results = {}

    for word, meaning in vocabulary.items():
        if search in word.lower():
            results[word] = meaning

    if limit is not None:
        results = dict(list(results.items())[:limit])

    return results


@app.get("/idioms")
def get_idiom(
    search: str = "",
    limit: int | None = Query(default=None, ge=1, le=100)
):
    search = search.strip().lower()
    results = {}

    for idiom, meaning in idioms.items():
        if search in idiom.lower():
            results[idiom] = meaning
    
        if limit is not None:
            results = dict(list(results.items())[:limit])
    
        return results