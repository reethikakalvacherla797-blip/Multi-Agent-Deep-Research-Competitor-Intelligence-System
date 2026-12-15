from .llm import ask_llm

def planner_agent(state):
    topic = state["topic"]
    prompt = f"Create five concise research plan bullets for {topic}. Focus: {state.get('focus','general market and competitor research')}. Do not invent facts."
    answer = ask_llm(prompt)
    plan = ([x.strip(" -*\\t") for x in answer.splitlines() if x.strip()] if answer else [
        f"Understand the company or industry context for {topic}.",
        "Find official company pages describing products and services.",
        "Find independent sources about competitors and market positioning.",
        "Collect source-backed pricing, customer, and recent-development information where available.",
        "Compare findings and flag claims requiring manual verification."
    ])
    queries = [
        f"{topic} official website products services",
        f"{topic} competitors alternatives market",
        f"{topic} pricing customers business model",
        f"{topic} recent news developments",
        f"{topic} industry market analysis"
    ]
    return {"research_plan": plan, "search_queries": queries}
