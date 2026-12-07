from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BudgetType(str, Enum):
    """Specifies the time period for limiting table usage in queries and jobs. For calendar-based periods, the budget
    can renew if auto refresh is enabled. For lifetime budgets, the limit applies to the total usage throughout the
    collaboration. Valid values are: CALENDAR_DAY - Limit table usage per day. CALENDAR_WEEK - Limit table usage per
    week. CALENDAR_MONTH - Limit table usage per month. LIFETIME - Limit total table usage for the collaboration
    duration."""

    CALENDAR_DAY = "CALENDAR_DAY"
    CALENDAR_MONTH = "CALENDAR_MONTH"
    CALENDAR_WEEK = "CALENDAR_WEEK"
    LIFETIME = "LIFETIME"

    __str__ = str.__str__


BudgetTypeOrStr: TypeAlias = Annotated[BudgetType | str, open_enum_validator(BudgetType)]
