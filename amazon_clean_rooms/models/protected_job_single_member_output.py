from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ProtectedJobSingleMemberOutput(SdkBaseModel):
    account_id: str = Field(alias="accountId")
    """The Amazon Web Services account ID of the member in the collaboration who can receive results from analyses."""


class ProtectedJobSingleMemberOutputDict(TypedDict):
    account_id: str
