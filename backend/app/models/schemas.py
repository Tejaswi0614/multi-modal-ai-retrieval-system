from pydantic import BaseModel
from typing import Optional, List


class TextUploadRequest(BaseModel):
    title: str
    content: str
    category: Optional[str] = "general"


class SearchRequest(BaseModel):
    query: str
    top_k: int = 5


class SearchResult(BaseModel):
    id: str
    title: str
    content: Optional[str] = None
    file_type: str
    score: float
    source: Optional[str] = None


class SearchResponse(BaseModel):
    query: str
    total_results: int
    results: List[SearchResult]