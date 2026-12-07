from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .access_budgets_privacy_template_parameters_input import (
    AccessBudgetsPrivacyTemplateParametersInput,
    AccessBudgetsPrivacyTemplateParametersInputDict,
)
from .differential_privacy_template_parameters_input import (
    DifferentialPrivacyTemplateParametersInput,
    DifferentialPrivacyTemplateParametersInputDict,
)


class PrivacyBudgetTemplateParametersInput(SdkBaseModel):
    """Exactly one member is set."""

    differential_privacy: Optional[DifferentialPrivacyTemplateParametersInput] = Field(
        default=UNSET, alias="differentialPrivacy"
    )
    access_budget: Optional[AccessBudgetsPrivacyTemplateParametersInput] = Field(default=UNSET, alias="accessBudget")


class PrivacyBudgetTemplateParametersInputDict(TypedDict):
    differential_privacy: NotRequired[DifferentialPrivacyTemplateParametersInputDict]
    access_budget: NotRequired[AccessBudgetsPrivacyTemplateParametersInputDict]
