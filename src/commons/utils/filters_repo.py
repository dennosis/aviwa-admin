from datetime import datetime
from typing import Optional
from sqlalchemy.orm import InstrumentedAttribute
from sqlalchemy.sql.elements import ColumnElement
from sqlalchemy.sql import and_
from commons.utils.date import ensure_tz


def build_range_filters(
    column: InstrumentedAttribute[datetime],
    start: datetime,
    end: datetime,
    extra_filters: Optional[ColumnElement[bool]] = None,
) -> ColumnElement[bool]:

    start = ensure_tz(start)
    end = ensure_tz(end)

    range_filter = and_(column >= start, column <= end)

    if extra_filters is not None:
        return and_(range_filter, extra_filters)

    return range_filter
