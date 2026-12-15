import os
from tavily import TavilyClient

def search_agent(state):
    key = os.getenv("TAVILY_API_KEY", "").strip()
    if not key:
        raise RuntimeError("TAVILY_API_KEY is missing. Copy .env.example to .env and add your Tavily API key.")
    client = TavilyClient(api_key=key)
    results, seen = [], set()
    queries = state.get("search_queries", [])
    limit = int(state.get("max_results", 8))
    per_query = max(2, (limit + len(queries) - 1) // max(1, len(queries)))
    for query in queries:
        response = client.search(query=query, search_depth="advanced", max_results=per_query)
        for item in response.get("results", []):
            url = item.get("url", "")
            if url and url not in seen:
                seen.add(url)
                results.append({
                    "title": item.get("title", ""),
                    "url": url,
                    "content": item.get("content", ""),
                    "query": query
                })
            if len(results) >= limit:
                break
        if len(results) >= limit:
            break
    if not results:
        raise RuntimeError("No web results returned. Try a broader search topic or check your Tavily API key.")
    return {"sources": results}
