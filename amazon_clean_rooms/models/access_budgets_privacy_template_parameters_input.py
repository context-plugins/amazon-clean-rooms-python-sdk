from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .budget_parameter import BudgetParameter, BudgetParameterDict


class AccessBudgetsPrivacyTemplateParametersInput(SdkBaseModel):
    budget_parameters: list[BudgetParameter] = Field(alias="budgetParameters")
    """An array of budget parameters that define the access budget configuration for the privacy template."""

    resource_arn: str = Field(alias="resourceArn")
    """The Amazon Resource Name (ARN) of the resource associated with this privacy budget template."""


class AccessBudgetsPrivacyTemplateParametersInputDict(TypedDict):
    budget_parameters: list[BudgetParameterDict]
    resource_arn: str
