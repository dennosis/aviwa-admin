import re


def to_lower_camel(string: str) -> str:
    pascal_case = "".join(word.capitalize() for word in string.split("_"))
    return pascal_case[:1].lower() + pascal_case[1:] if pascal_case else string


def camel_to_snake(name: str) -> str:
    """Converte camelCase ou PascalCase para snake_case."""
    return re.sub(r"(?<!^)(?=[A-Z])", "_", name).lower()
