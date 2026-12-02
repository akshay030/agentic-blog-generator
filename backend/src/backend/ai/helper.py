from typing import List
from langchain_tavily import TavilySearch
from langchain_core.tools import ToolException
from backend.ai.state import State
from typing import Optional
from datetime import date
from langgraph.types import Send
from dotenv import load_dotenv

load_dotenv()


def _tavily_search(query: str, max_results: int = 5) -> List[dict]:
    tool = TavilySearch(max_results=max_results)
    try:
        response = tool.invoke({"query": query})
    except ToolException as exc:
        if "No search results found" in str(exc):
            return []
        raise RuntimeError(f"Tavily search failed for query {query!r}") from exc

    if isinstance(response, dict):
        if response.get("error"):
            raise RuntimeError(
                f"Tavily search failed for query {query!r}: {response['error']}"
            )
        results = response.get("results", [])
    elif isinstance(response, list):
        results = response
    else:
        raise TypeError(
            f"Unexpected Tavily response type: {type(response).__name__}"
        )

    normalized: List[dict] = []
    for r in results or []:
        if not isinstance(r, dict):
            continue
        normalized.append(
            {
                "title": r.get("title") or "",
                "url": r.get("url") or "",
                "content": r.get("content") or r.get("snippet") or "",
                "published_date": r.get("published_date") or r.get("published_at"),
                "source": r.get("source"),
            }
        )
    return normalized


def route_next(state: State) -> str:
    return "research" if state["needs_research"] else "orchestrator"


def _iso_to_date(s: Optional[str]) -> Optional[date]:
    if not s:
        return None
    try:
        return date.fromisoformat(s[:10])
    except Exception:
        return None


def fanout(state: State):
    assert state["plan"] is not None
    return [
        Send(
            "worker",
            {
                "task": task.model_dump(),
                "topic": state["topic"],
                "mode": state["mode"],
                "as_of": state["as_of"],
                "recency_days": state["recency_days"],
                "plan": state["plan"].model_dump(),
                "evidence": [e.model_dump() for e in state.get("evidence", [])],
            },
        )
        for task in state["plan"].tasks
    ]