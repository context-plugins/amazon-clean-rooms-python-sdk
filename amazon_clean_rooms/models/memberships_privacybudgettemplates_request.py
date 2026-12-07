from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.auto_refresh_memberships_privacybudgettemplates_request import (
    AutoRefreshMembershipsPrivacybudgettemplatesRequestOrStr,
)
from .enums.privacy_budget_type_variant_bxxniv import PrivacyBudgetTypeVariantBxxnivOrStr
from .privacy_budget_template_parameters_input import (
    PrivacyBudgetTemplateParametersInput,
    PrivacyBudgetTemplateParametersInputDict,
)


class MembershipsPrivacybudgettemplatesRequest(SdkBaseModel):
    auto_refresh: Optional[AutoRefreshMembershipsPrivacybudgettemplatesRequestOrStr] = Field(
        default=UNSET, alias="autoRefresh"
    )
    """How often the privacy budget refreshes. If you plan to regularly bring new data into the collaboration, you can
    use CALENDAR_MONTH to automatically get a new privacy budget for the collaboration every calendar month. Choosing
    this option allows arbitrary amounts of information to be revealed about rows of the data when repeatedly queries
    across refreshes. Avoid choosing this if the same rows will be repeatedly queried between privacy budget
    refreshes."""

    privacy_budget_type: PrivacyBudgetTypeVariantBxxnivOrStr = Field(alias="privacyBudgetType")
    """Specifies the type of the privacy budget template."""

    parameters: PrivacyBudgetTemplateParametersInput
    """Exactly one member is set."""

    tags: Optional[dict[str, str]] = UNSET
    """An optional label that you can assign to a resource when you create it. Each tag consists of a key and an
    optional value, both of which you define. When you use tagging, you can also use tag-based access control in IAM
    policies to control access to this resource."""


class MembershipsPrivacybudgettemplatesRequestDict(TypedDict):
    auto_refresh: NotRequired[AutoRefreshMembershipsPrivacybudgettemplatesRequestOrStr]
    privacy_budget_type: PrivacyBudgetTypeVariantBxxnivOrStr
    parameters: PrivacyBudgetTemplateParametersInputDict
    tags: NotRequired[dict[str, str]]
