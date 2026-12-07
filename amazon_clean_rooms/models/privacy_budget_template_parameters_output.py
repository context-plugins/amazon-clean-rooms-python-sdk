from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .access_budgets_privacy_template_parameters_output import (
    AccessBudgetsPrivacyTemplateParametersOutput,
    AccessBudgetsPrivacyTemplateParametersOutputDict,
)
from .differential_privacy_template_parameters_output import (
    DifferentialPrivacyTemplateParametersOutput,
    DifferentialPrivacyTemplateParametersOutputDict,
)


class PrivacyBudgetTemplateParametersOutput(SdkBaseModel):
    """Exactly one member is set."""

    differential_privacy: Optional[DifferentialPrivacyTemplateParametersOutput] = Field(
        default=UNSET, alias="differentialPrivacy"
    )
    access_budget: Optional[AccessBudgetsPrivacyTemplateParametersOutput] = Field(default=UNSET, alias="accessBudget")


class PrivacyBudgetTemplateParametersOutputDict(TypedDict):
    differential_privacy: NotRequired[DifferentialPrivacyTemplateParametersOutputDict]
    access_budget: NotRequired[AccessBudgetsPrivacyTemplateParametersOutputDict]
