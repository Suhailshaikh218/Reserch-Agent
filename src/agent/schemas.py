from pydantic import BaseModel, HttpUrl
from typing import List, Optional

# 🔹 Ek single search result ka schema
class SearchResult(BaseModel):
    title: str
    snippet: str
    link: HttpUrl

# 🔹 Web search response ka schema
class SearchResponse(BaseModel):
    query: str
    results: List[SearchResult]

# 🔹 Summarization output ka schema
class SummaryResponse(BaseModel):
    query: str
    summary: str
    sources: List[str]  # List of links used in summary
    model: Optional[str] = "gpt-4o-mini"
