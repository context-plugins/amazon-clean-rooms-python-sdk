from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProtectedJobDirectAnalysisConfigurationDetails(SdkBaseModel):
    receiver_account_ids: Optional[list[str]] = Field(default=UNSET, alias="receiverAccountIds")
    """The receiver account IDs."""


class ProtectedJobDirectAnalysisConfigurationDetailsDict(TypedDict):
    receiver_account_ids: NotRequired[list[str]]
