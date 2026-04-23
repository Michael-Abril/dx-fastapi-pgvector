from fastapi import FastAPI
from pydantic import BaseModel
import os

app = FastAPI(title="DX FastAPI pgvector Test", version="1.0.0")

class SearchQuery(BaseModel):
    query: str
    limit: int = 5

@app.get("/")
def root():
    return {
        "app": "dx-fastapi-pgvector",
        "status": "running",
        "version": "1.0.0"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/search")
def semantic_search(req: SearchQuery):
    # Simulated vector search response (no real DB needed for DX test)
    return {
        "query": req.query,
        "results": [
            {"id": 1, "text": "Sample result 1", "score": 0.95},
            {"id": 2, "text": "Sample result 2", "score": 0.87},
        ],
        "limit": req.limit
    }
