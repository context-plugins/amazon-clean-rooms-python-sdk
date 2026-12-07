from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .access_budgets_privacy_template_update_parameters import (
    AccessBudgetsPrivacyTemplateUpdateParameters,
    AccessBudgetsPrivacyTemplateUpdateParametersDict,
)
from .differential_privacy_template_update_parameters import (
    DifferentialPrivacyTemplateUpdateParameters,
    DifferentialPrivacyTemplateUpdateParametersDict,
)


class PrivacyBudgetTemplateUpdateParameters(SdkBaseModel):
    """Exactly one member is set."""

    differential_privacy: Optional[DifferentialPrivacyTemplateUpdateParameters] = Field(
        default=UNSET, alias="differentialPrivacy"
    )
    access_budget: Optional[AccessBudgetsPrivacyTemplateUpdateParameters] = Field(default=UNSET, alias="accessBudget")


class PrivacyBudgetTemplateUpdateParametersDict(TypedDict):
    differential_privacy: NotRequired[DifferentialPrivacyTemplateUpdateParametersDict]
    access_budget: NotRequired[AccessBudgetsPrivacyTemplateUpdateParametersDict]
