def to_markdown(result):
    lines = [
        "# Deep Research & Competitor Intelligence Report",
        "",
        f"**Topic:** {result.get('topic', '')}",
        f"**Focus:** {result.get('focus') or 'General research'}",
        "",
        "## Research plan"
    ]
    lines += [f"- {x}" for x in result.get("research_plan", [])]
    lines += ["", "## Key findings", "", result.get("key_findings", "")]
    lines += ["", "## Competitor analysis", ""]
    rows = result.get("competitors", [])
    if rows:
        lines += ["| Company | Products/services | Positioning | Pricing | Evidence |",
                  "|---|---|---|---|---|"]
        for row in rows:
            vals = [str(row.get(k, "Not found")).replace("|", "\\\\|").replace("\\n", " ")
                    for k in ("company", "products_services", "positioning", "pricing", "evidence")]
            lines.append("| " + " | ".join(vals) + " |")
    else:
        lines.append("No structured competitor comparison was generated.")
    lines += ["", "## Verification flags", ""]
    lines += [f"- {x}" for x in result.get("verification_flags", [])]
    lines += ["", "## Sources", ""]
    for i, source in enumerate(result.get("sources", []), 1):
        lines.append(f"{i}. [{source.get('title') or source.get('url')}]({source.get('url')})")
        lines.append(f"   - {(source.get('content') or '')[:650]}")
    lines += ["", "---", "Educational prototype. Independently review sources, dates, and claims."]
    return "\\n".join(lines)
