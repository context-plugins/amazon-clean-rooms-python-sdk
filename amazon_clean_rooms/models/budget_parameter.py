from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.auto_refresh_aws_clean_rooms_service_privacybudgettemplates_api import (
    AutoRefreshAwsCleanRoomsServicePrivacybudgettemplatesApiOrStr,
)
from .enums.type_aws_clean_rooms_service_privacybudgettemplates_api import (
    TypeAwsCleanRoomsServicePrivacybudgettemplatesApiOrStr,
)


class BudgetParameter(SdkBaseModel):
    type_: TypeAwsCleanRoomsServicePrivacybudgettemplatesApiOrStr = Field(alias="type")
    """The type of budget parameter being configured."""

    budget: int
    """The budget allocation amount for this specific parameter."""

    auto_refresh: Optional[AutoRefreshAwsCleanRoomsServicePrivacybudgettemplatesApiOrStr] = Field(
        default=UNSET, alias="autoRefresh"
    )
    """Whether this individual budget parameter automatically refreshes when the budget period resets."""


class BudgetParameterDict(TypedDict):
    type_: TypeAwsCleanRoomsServicePrivacybudgettemplatesApiOrStr
    budget: int
    auto_refresh: NotRequired[AutoRefreshAwsCleanRoomsServicePrivacybudgettemplatesApiOrStr]
