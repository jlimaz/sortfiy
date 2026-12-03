from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from engine.search import linear_search, binary_search
from engine.sorts import bubble_sort, selection_sort, insertion_sort, merge_sort, quick_sort

SEARCHES = {"linear": linear_search, "binary": binary_search}
SORTS = {
    "bubble": bubble_sort,
    "selection": selection_sort,
    "insertion": insertion_sort,
    "merge": merge_sort,
    "quick": quick_sort,
}

app = FastAPI(title="Sortify API")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])


class TraceRequest(BaseModel):
    # every step copies the whole array and the sorts make O(n²) steps, so keep n small.
    array: list[int] = Field(max_length=128)
    target: int | None = None


@app.get("/algorithms")
def algorithms():
    return {"search": list(SEARCHES), "sort": list(SORTS)}


@app.post("/trace/{algorithm}")
def trace(algorithm: str, body: TraceRequest):
    if algorithm in SORTS:
        steps = SORTS[algorithm](body.array)
    elif algorithm in SEARCHES:
        if body.target is None:
            raise HTTPException(400, "Target is required for searches")
        steps = SEARCHES[algorithm](body.array, body.target)
    else:
        raise HTTPException(404, f"Unknown algorithm: {algorithm}")
    return list(steps)
