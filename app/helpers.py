from collections.abc import Sequence
from datetime import date, datetime, timedelta
from typing import cast

from fastapi import HTTPException, status

from app.constants import SOURCE_TZ

_DATE_FORMAT = "%d-%m-%Y"


# mappers
def to_int_pair(values: Sequence[int | None] | None) -> tuple[int | None, int | None]:
    if not values or len(values) < 2:
        return None, None
    first, second = values[0], values[1]
    return (
        int(first) if first is not None else None,
        int(second) if second is not None else None,
    )


def resolve_date(day: str) -> date:
    today = datetime.now(SOURCE_TZ).date()
    offsets = {"yesterday": -1, "today": 0, "tomorrow": 1}

    if day in offsets:
        return today + timedelta(days=offsets[day])

    normalized = day.replace("/", "-")

    try:
        return datetime.strptime(normalized, _DATE_FORMAT).date()  # noqa: DTZ007
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Use date format: DD-MM-YYYY (e.g. 06-07-2026 or 06/07/2026)",
        ) from None


def as_dict(value: object) -> dict[str, object]:
    return cast(dict[str, object], value)


def score_to_int(value: object) -> int:
    return int(value) if isinstance(value, (str, int, float)) else 0
