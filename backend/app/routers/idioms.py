from fastapi import APIRouter, HTTPException, Query
from app.data.idioms import idioms

router = APIRouter(
    prefix="/idioms",
    tags=["Idioms"]
)


@router.get("")
def get_idioms(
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


@router.get("/{idiom}")
def get_idiom(idiom: str):
    idiom = idiom.strip().lower()

    for key, meaning in idioms.items():
        if key.lower() == idiom:
            return {
                "idiom": key,
                "meaning": meaning
            }

    raise HTTPException(
        status_code=404,
        detail="Idiom not found"
    )