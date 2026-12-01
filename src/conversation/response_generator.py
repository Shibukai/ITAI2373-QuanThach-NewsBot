"""
Response Generator: turns structured query results into readable answers.
"""


class ResponseGenerator:
    """Formats conversational responses for CLI and Web UI."""

    def generate(self, query_result: dict) -> str:
        intent = query_result.get("intent", "search")
        filters = query_result.get("filters", {})
        matches = query_result.get("matches", [])

        filter_parts = [f"{k}={v}" for k, v in filters.items() if v]
        filter_str = f" (filters: {', '.join(filter_parts)})" if filter_parts else ""

        if not matches:
            return (
                f"Detected intent '{intent}'{filter_str}. "
                "No matching articles are indexed yet—add or analyze articles first to search them."
            )

        lines = [f"Found {len(matches)} relevant article(s) for intent '{intent}'{filter_str}:"]
        for i, m in enumerate(matches, 1):
            snippet = m["text"][:140].replace("\n", " ")
            lines.append(f"{i}. [score {m['score']}] {snippet}...")
        return "\n".join(lines)
