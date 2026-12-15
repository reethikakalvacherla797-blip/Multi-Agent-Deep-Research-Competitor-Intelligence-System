import re

def verification_agent(state):
    flags = list(state.get("claims_to_check", []))
    sources = state.get("sources", [])
    if len(sources) < 3:
        flags.append("Fewer than three unique sources collected; broaden the search.")
    findings = state.get("key_findings", "")
    refs = set(re.findall(r"\\[S(\\d+)\\]", findings))
    for ref in refs:
        if int(ref) < 1 or int(ref) > len(sources):
            flags.append(f"Invalid source reference [S{ref}] in findings.")
    if not refs and findings and "source-snippet digest" not in findings:
        flags.append("No [S#] citation markers found in findings; manually verify every claim.")
    for item in state.get("competitors", []):
        if not str(item.get("evidence", "")).strip():
            flags.append(f"Competitor {item.get('company', 'Unknown')} has no evidence reference.")
    flags.append("These automated checks validate citation references and coverage only; they do not prove factual accuracy.")
    return {"verification_flags": flags}
