from datetime import datetime
from zoneinfo import ZoneInfo



DEFAULT_TZ = "America/Sao_Paulo"


def ensure_tz(value: datetime, tz: str = DEFAULT_TZ) -> datetime:
    """Se o datetime for naive, assume o timezone informado (default)."""
    if value.tzinfo is None:
        return value.replace(tzinfo=ZoneInfo(tz))
    return value
