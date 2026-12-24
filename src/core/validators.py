from typing import Optional, Union
from commons.utils.urls import check_url
from core.exceptions import ValidationError


def validate_string(
    value,
    *,
    field_name: Optional[str] = None,
    min_length: int = 1,
    strip: bool = True,
):
    if not isinstance(value, str):
        raise ValidationError(
            f"O campo{f' {field_name}' if field_name else ''} deve ser uma string."
        )

    if strip:
        value = value.strip()

    if len(value) < min_length:
        raise ValidationError(
            f"O campo{f' {field_name}' if field_name else ''} "
            f"deve ter no mínimo {min_length} caracteres."
        )

    return value


def validate_url(
    value,
    *,
    field_name: Optional[str],
) -> str:
    if not check_url(value):
        raise ValidationError(
            f"O campo '{field_name}' deve incluir um esquema (ex: https://) e um domínio válido."
        )
    return value.replace(" ", "")


def validate_positive_number(
    value: Union[int, float],
    *,
    field_name: Optional[str],
) -> Union[int, float]:
    if value < 0:
        raise ValidationError(f"O campo '{field_name}' não pode ser um número negativo")

    return value
