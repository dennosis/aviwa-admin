from enum import StrEnum
from datetime import datetime
from sqlalchemy.orm import InstrumentedAttribute
from sqlalchemy.sql.elements import ColumnElement
from sqlalchemy import extract, func
from commons.utils.date import DEFAULT_TZ


class WeekdayMode(StrEnum):
    DOW = "dow"  # 0 = domingo ... 6 = sábado
    ISODOW = "isodow"  # 1 = segunda ... 7 = domingo


def to_local_time(
    column: InstrumentedAttribute[datetime], tz: str = DEFAULT_TZ
) -> ColumnElement:
    """Converte a coluna (timestamptz) para o horário local do tz informado."""
    return func.timezone(tz, column)


def build_hour_column(
    column: InstrumentedAttribute[datetime], label="hour"
) -> ColumnElement:
    """Extrai a hora do dia (0-23), respeitando o timezone informado."""
    return extract("hour", to_local_time(column)).label(label)


def build_weekday_column(
    column: InstrumentedAttribute[datetime],
    mode: WeekdayMode = WeekdayMode.ISODOW,
    label="day",
) -> ColumnElement:
    """Extrai o dia da semana, respeitando o timezone informado.
    DOW: 0=domingo…6=sábado | ISODOW: 1=segunda…7=domingo."""
    return extract(mode, to_local_time(column)).label(label)


def build_day_of_month_column(
    column: InstrumentedAttribute[datetime], label="day"
) -> ColumnElement:
    """Extrai o dia do mês (1-31), respeitando o timezone informado."""
    return extract("day", to_local_time(column)).label(label)


def build_month_column(
    column: InstrumentedAttribute[datetime], label="month"
) -> ColumnElement:
    """Extrai o mês do ano (1-12), respeitando o timezone informado."""
    return extract("month", to_local_time(column)).label(label)


def build_week_of_month_column(
    column: InstrumentedAttribute[datetime], label="week_of_month"
) -> ColumnElement:
    """Extrai a semana do mês (1-5), calculada a partir do dia do mês local."""
    return (func.ceil(extract("day", to_local_time(column)) / 7)).label(label)


def build_day_trunc_column(
    column: InstrumentedAttribute[datetime],
    label: str = "day",
) -> ColumnElement:
    """Trunca o datetime para o dia, respeitando o timezone informado."""
    return func.date_trunc("day", to_local_time(column)).label(label)
