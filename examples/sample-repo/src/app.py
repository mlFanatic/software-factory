"""Sample app."""

def health() -> dict:
    """Return liveness."""
    return {"status": "ok"}
