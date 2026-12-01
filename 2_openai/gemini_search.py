"""
Web search tool for the OpenAI Agents SDK, powered by Gemini + Google Search.

OpenAI's hosted `WebSearchTool` only works with OpenAI models, so this replaces it.
It asks Gemini to search Google (a feature called "grounding") and returns a
summary of what it found, plus the source links. Uses your GOOGLE_API_KEY.

Usage:
    from gemini_search import web_search
    agent = Agent(..., tools=[web_search])
"""

import os

from agents import function_tool
from google import genai
from google.genai import types

SEARCH_MODEL = "gemini-3.6-flash"

_client = None


def _get_client() -> genai.Client:
    global _client
    if _client is None:
        _client = genai.Client(api_key=os.environ["GOOGLE_API_KEY"])
    return _client


@function_tool
async def web_search(query: str) -> str:
    """Search the web using Google and return a summary of the results with source links.

    Args:
        query: The search term or question to look up.
    """
    response = await _get_client().aio.models.generate_content(
        model=SEARCH_MODEL,
        contents=f"Search the web for: {query}\nReport the key facts you find, concisely.",
        config=types.GenerateContentConfig(
            tools=[types.Tool(google_search=types.GoogleSearch())]
        ),
    )
    text = response.text or "No results found."

    sources = []
    try:
        for chunk in response.candidates[0].grounding_metadata.grounding_chunks or []:
            if chunk.web and chunk.web.uri:
                sources.append(f"- {chunk.web.title}: {chunk.web.uri}")
    except (AttributeError, IndexError, TypeError):
        pass

    if sources:
        text += "\n\nSources:\n" + "\n".join(sources[:8])
    return text
