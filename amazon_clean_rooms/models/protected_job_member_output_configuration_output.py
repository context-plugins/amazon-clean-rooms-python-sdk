from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ProtectedJobMemberOutputConfigurationOutput(SdkBaseModel):
    account_id: str = Field(alias="accountId")
    """The account ID."""


class ProtectedJobMemberOutputConfigurationOutputDict(TypedDict):
    account_id: str
