# Maps report_id -> config dict (resets on restart)
_configs: dict[str, dict] = {}


def save_config(report_id: str, config: dict) -> None:
    """Save a report configuration."""
    _configs[report_id] = config


def get_config(report_id: str) -> dict | None:
    """Retrieve a report config by ID, or None if not found."""
    return _configs.get(report_id)


def list_configs() -> list[dict]:
    """Return all report configurations as a list."""
    return list(_configs.values())


def exists(report_id: str) -> bool:
    """Check whether a report config exists."""
    return report_id in _configs
