from langgraph.graph import StateGraph, END
from .state import ResearchState
from .planner_agent import planner_agent
from .search_agent import search_agent
from .analysis_agent import analysis_agent
from .verification_agent import verification_agent
from .report_agent import report_agent

def build_graph():
    graph = StateGraph(ResearchState)
    graph.add_node("planner_agent", planner_agent)
    graph.add_node("web_research_agent", search_agent)
    graph.add_node("competitor_analysis_agent", analysis_agent)
    graph.add_node("fact_verification_agent", verification_agent)
    graph.add_node("report_generation_agent", report_agent)
    graph.set_entry_point("planner_agent")
    graph.add_edge("planner_agent", "web_research_agent")
    graph.add_edge("web_research_agent", "competitor_analysis_agent")
    graph.add_edge("competitor_analysis_agent", "fact_verification_agent")
    graph.add_edge("fact_verification_agent", "report_generation_agent")
    graph.add_edge("report_generation_agent", END)
    return graph.compile()

research_graph = build_graph()

def run_research(topic: str, focus: str = "", max_results: int = 8):
    return research_graph.invoke({"topic": topic, "focus": focus, "max_results": max_results})
