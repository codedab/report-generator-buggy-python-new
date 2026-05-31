def get_schedule() -> dict:
    """Return the current scheduling configuration."""
    return {
        "interval_minutes": 60,
        "timezone": "UTC",
        "enabled": True,
    }
