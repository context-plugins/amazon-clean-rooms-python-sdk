from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.privacy_budget_type_variant_bxxniv import PrivacyBudgetTypeVariantBxxnivOrStr
from .privacy_budget_template_update_parameters import (
    PrivacyBudgetTemplateUpdateParameters,
    PrivacyBudgetTemplateUpdateParametersDict,
)


class MembershipsPrivacybudgettemplatesRequestUpdatePrivacyBudgetTemplate(SdkBaseModel):
    privacy_budget_type: PrivacyBudgetTypeVariantBxxnivOrStr = Field(alias="privacyBudgetType")
    """Specifies the type of the privacy budget template."""

    parameters: Optional[PrivacyBudgetTemplateUpdateParameters] = UNSET
    """Exactly one member is set."""


class MembershipsPrivacybudgettemplatesRequestUpdatePrivacyBudgetTemplateDict(TypedDict):
    privacy_budget_type: PrivacyBudgetTypeVariantBxxnivOrStr
    parameters: NotRequired[PrivacyBudgetTemplateUpdateParametersDict]
