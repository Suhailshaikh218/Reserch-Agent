def check_safe_query(query: str) -> bool:
    """
    Placeholder guardrail.
    Returns False if query is unsafe.
    """
    banned_words = ["hack", "illegal", "terrorism" , "sexual"]
    return not any(bad in query.lower() for bad in banned_words)
