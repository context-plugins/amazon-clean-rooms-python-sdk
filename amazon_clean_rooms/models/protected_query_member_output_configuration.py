from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ProtectedQueryMemberOutputConfiguration(SdkBaseModel):
    account_id: str = Field(alias="accountId")
    """The unique identifier for the account."""


class ProtectedQueryMemberOutputConfigurationDict(TypedDict):
    account_id: str
