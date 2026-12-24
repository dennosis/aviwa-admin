from pydantic import ConfigDict

BASE_CONFIG = ConfigDict(
    from_attributes=True,
    validate_by_name=True,
    populate_by_name=True,
)
