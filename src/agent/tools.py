import os
import logging
from dotenv import load_dotenv
from serpapi import GoogleSearch
import google.generativeai as genai

from .schemas import SearchResult, SearchResponse
from .utils import get_logger, timer, safe_run

# Load env variables
load_dotenv()
logger = get_logger(__name__)

# --- SerpAPI setup ---
SERPAPI_API_KEY = os.getenv("SERPAPI_API_KEY")
if not SERPAPI_API_KEY:
    raise ValueError("SERPAPI_API_KEY not found in .env file")

# --- Gemini setup ---
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file")

genai.configure(api_key=GEMINI_API_KEY)


@safe_run
@timer
def search_web(query: str, num_results: int = 5) -> SearchResponse:
    """Perform a web search using SerpAPI and return structured results."""
    logger.info(f"Searching web for query: {query}")

    params = {
        "engine": "google",
        "q": query,
        "api_key": SERPAPI_API_KEY,
        "num": num_results,
    }

    search = GoogleSearch(params)
    results = search.get_dict()

    organic_results = results.get("organic_results", [])
    search_results = []

    for item in organic_results[:num_results]:
        search_results.append(
            SearchResult(
                title=item.get("title", "No title"),
                link=item.get("link", ""),
                snippet=item.get("snippet", "")
            )
        )

    return SearchResponse(
        query=query,
        results=search_results,
        total_results=len(search_results)
    )


def ask_gemini(prompt: str) -> str:
    """Send prompt to Google Gemini model and return response text."""
    try:
        model = genai.GenerativeModel("gemini-1.5-flash")
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        logger.error(f"Gemini API error: {e}")
        return "⚠️ Gemini API call failed."
