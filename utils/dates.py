from datetime import date
from typing import Optional

MONTHS: tuple[str, ...] = (
    "enero", "febrero", "marzo", "abril", "mayo", "junio",
    "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"
)


def month_name_is(month: int) -> str:
    if month < 1 or month > 12:
        raise ValueError("Mes fuera de rango. Debe ser 1..12.")
    return MONTHS[month - 1]


def format_date(date: date) -> str:
    return f"{date.day} de {month_name_is(date.month)} {date.year}"


def date_range_is(start_date: Optional[date], end_date: Optional[date]) -> str:
    if not start_date:
        return ""
    start = format_date(start_date)
    if end_date:
        end = format_date(end_date)
        return f"{start} – {end}"
    return start
