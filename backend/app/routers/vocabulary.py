from fastapi import APIRouter, HTTPException, Query
from app.data.vocabulary import vocabulary

router = APIRouter(
    prefix="/vocabulary",
    tags=["Vocabulary"]
)


@router.get("")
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


@router.get("/{word}")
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