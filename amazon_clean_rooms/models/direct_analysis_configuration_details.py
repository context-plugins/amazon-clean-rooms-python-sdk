from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DirectAnalysisConfigurationDetails(SdkBaseModel):
    receiver_account_ids: Optional[list[str]] = Field(default=UNSET, alias="receiverAccountIds")
    """The account IDs for the member who received the results of a protected query."""


class DirectAnalysisConfigurationDetailsDict(TypedDict):
    receiver_account_ids: NotRequired[list[str]]
