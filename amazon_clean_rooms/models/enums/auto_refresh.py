from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoRefresh(str, Enum):
    """Indicates whether the budget automatically refreshes for each time period specified in budgetType. Valid values
    are: ENABLED - The budget refreshes automatically at the start of each period. DISABLED - The budget must be
    refreshed manually. NULL - The value is null when budgetType is set to LIFETIME."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


AutoRefreshOrStr: TypeAlias = Annotated[AutoRefresh | str, open_enum_validator(AutoRefresh)]
