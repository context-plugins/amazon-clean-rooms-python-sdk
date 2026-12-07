from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ProtectedQuerySingleMemberOutput(SdkBaseModel):
    account_id: str = Field(alias="accountId")
    """The Amazon Web Services account ID of the member in the collaboration who can receive results for the query."""


class ProtectedQuerySingleMemberOutputDict(TypedDict):
    account_id: str
