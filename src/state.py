from typing import TypedDict

class ResearchState(TypedDict, total=False):
    topic: str
    focus: str
    max_results: int
    research_plan: list[str]
    search_queries: list[str]
    sources: list[dict]
    competitors: list[dict]
    key_findings: str
    claims_to_check: list[str]
    verification_flags: list[str]
    report: str
