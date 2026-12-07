from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.auto_refresh import AutoRefreshOrStr
from .enums.budget_type import BudgetTypeOrStr


class AccessBudgetDetails(SdkBaseModel):
    start_time: str = Field(alias="startTime")
    """The start time for the access budget period."""

    end_time: Optional[str] = Field(default=UNSET, alias="endTime")
    """The end time for the access budget period."""

    remaining_budget: int = Field(alias="remainingBudget")
    """The remaining budget amount available for use within this access budget."""

    budget: int
    """The total budget allocation amount for this access budget."""

    budget_type: BudgetTypeOrStr = Field(alias="budgetType")
    """Specifies the time period for limiting table usage in queries and jobs. For calendar-based periods, the budget
    can renew if auto refresh is enabled. For lifetime budgets, the limit applies to the total usage throughout the
    collaboration. Valid values are: CALENDAR_DAY - Limit table usage per day. CALENDAR_WEEK - Limit table usage per
    week. CALENDAR_MONTH - Limit table usage per month. LIFETIME - Limit total table usage for the collaboration
    duration."""

    auto_refresh: Optional[AutoRefreshOrStr] = Field(default=UNSET, alias="autoRefresh")
    """Indicates whether the budget automatically refreshes for each time period specified in budgetType. Valid values
    are: ENABLED - The budget refreshes automatically at the start of each period. DISABLED - The budget must be
    refreshed manually. NULL - The value is null when budgetType is set to LIFETIME."""


class AccessBudgetDetailsDict(TypedDict):
    start_time: str
    end_time: NotRequired[str]
    remaining_budget: int
    budget: int
    budget_type: BudgetTypeOrStr
    auto_refresh: NotRequired[AutoRefreshOrStr]
