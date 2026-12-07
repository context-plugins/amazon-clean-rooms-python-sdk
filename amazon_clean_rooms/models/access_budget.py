from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .access_budget_details import AccessBudgetDetails, AccessBudgetDetailsDict


class AccessBudget(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The Amazon Resource Name (ARN) of the access budget resource."""

    details: list[AccessBudgetDetails]
    """Detailed budget information including time bounds, remaining budget, and refresh settings."""

    aggregate_remaining_budget: int = Field(alias="aggregateRemainingBudget")
    """The total remaining budget across all budget parameters, showing the lower value between the per-period budget
    and lifetime budget for this access budget. For individual parameter budgets, see remainingBudget."""


class AccessBudgetDict(TypedDict):
    resource_arn: str
    details: list[AccessBudgetDetailsDict]
    aggregate_remaining_budget: int
