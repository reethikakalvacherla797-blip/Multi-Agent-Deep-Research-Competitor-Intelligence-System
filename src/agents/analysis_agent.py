import json
from .llm import ask_llm

def analysis_agent(state):
    sources = state.get("sources", [])
    source_text = "\\n\\n".join(
        f"[S{i+1}] {s.get('title')}\\nURL: {s.get('url')}\\nSnippet: {s.get('content')}"
        for i, s in enumerate(sources)
    )
    prompt = f"""
You are a careful market research analyst. Topic: {state.get('topic')}.
Focus: {state.get('focus') or 'company and competitor overview'}.
Use ONLY the source material. Do not invent facts. If pricing is absent, write "Not found in collected sources".
Return valid JSON with keys:
"key_findings": concise synthesis with [S1] citations;
"competitors": array of objects with company, products_services, positioning, pricing, evidence;
"claims_to_check": array of weakly supported or conflicting claims.
Include up to six competitors only when supported by the sources.
SOURCE MATERIAL:
{source_text}
"""
    answer = ask_llm(prompt)
    if not answer:
        digest = "\\n".join(f"- {s.get('title')}: {s.get('content')} ({s.get('url')})" for s in sources)
        return {
            "key_findings": "GROQ_API_KEY is not configured. This is a source-snippet digest, not an LLM-generated analysis.\\n\\n" + digest,
            "competitors": [],
            "claims_to_check": ["Configure GROQ_API_KEY to enable structured competitor analysis."]
        }
    try:
        cleaned = answer.strip()
        if cleaned.startswith("```"):
            cleaned = cleaned.split("\\n", 1)[1].rsplit("```", 1)[0].strip()
        data = json.loads(cleaned)
        return {
            "key_findings": str(data.get("key_findings", "")),
            "competitors": data.get("competitors", []) if isinstance(data.get("competitors", []), list) else [],
            "claims_to_check": data.get("claims_to_check", []) if isinstance(data.get("claims_to_check", []), list) else []
        }
    except Exception:
        return {
            "key_findings": answer,
            "competitors": [],
            "claims_to_check": ["LLM output was not valid JSON; manually review the findings and sources."]
        }
