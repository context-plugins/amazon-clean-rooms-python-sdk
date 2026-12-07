from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ProtectedJobMemberOutputConfigurationInput(SdkBaseModel):
    account_id: str = Field(alias="accountId")
    """The account ID."""


class ProtectedJobMemberOutputConfigurationInputDict(TypedDict):
    account_id: str
