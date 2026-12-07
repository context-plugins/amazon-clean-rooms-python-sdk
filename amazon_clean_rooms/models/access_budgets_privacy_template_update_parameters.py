from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .budget_parameter import BudgetParameter, BudgetParameterDict


class AccessBudgetsPrivacyTemplateUpdateParameters(SdkBaseModel):
    budget_parameters: list[BudgetParameter] = Field(alias="budgetParameters")
    """Updated array of budget parameters for the access budget configuration."""


class AccessBudgetsPrivacyTemplateUpdateParametersDict(TypedDict):
    budget_parameters: list[BudgetParameterDict]
