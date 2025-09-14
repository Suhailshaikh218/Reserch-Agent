import os
from dotenv import load_dotenv

from .tools import search_web, ask_gemini
from .schemas import SummaryResponse, SearchResult

# Load environment variables
load_dotenv()


class ResearchAgent:
    def __init__(self, model_name: str = "gemini-1.5-flash"):
        self.model_name = model_name

    def run(self, query: str) -> SummaryResponse:
        # Step 1: Web search (SerpAPI)
        search_response = search_web(query, num_results=5)

        if not search_response.results:
            return SummaryResponse(
                query=query,
                summary="No results found.",
                sources=[],
                model=self.model_name,
            )

        # Step 2: Format results for AI model
        sources_text = "\n".join(
            [
                f"{i+1}. {r.title} - {r.snippet} ({r.link})"
                for i, r in enumerate(search_response.results)
            ]
        )

        # Step 3: Prompt
        prompt = f"""
You are a research assistant. Summarize the following search results for the query: "{query}".
Make the answer clear, short, and informative. 
Always include numbered references like [1], [2] and list the sources at the end.

Search Results:
{sources_text}
"""

        # Step 4: Gemini summarization
        summary_text = ask_gemini(prompt)

        # Step 5: Return structured response
        sources = [str(r.link) for r in search_response.results]

        return SummaryResponse(
            query=query,
            summary=summary_text,
            sources=sources,
            model=self.model_name,
        )
