from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .protected_query_distribute_output import ProtectedQueryDistributeOutput, ProtectedQueryDistributeOutputDict
from .protected_query_s3_output import ProtectedQueryS3Output, ProtectedQueryS3OutputDict
from .protected_query_single_member_output import ProtectedQuerySingleMemberOutput, ProtectedQuerySingleMemberOutputDict


class ProtectedQueryOutput(SdkBaseModel):
    """Exactly one member is set."""

    s3: Optional[ProtectedQueryS3Output] = UNSET
    member_list: Optional[list[ProtectedQuerySingleMemberOutput]] = Field(default=UNSET, alias="memberList")
    """The list of member Amazon Web Services account(s) that received the results of the query."""

    distribute: Optional[ProtectedQueryDistributeOutput] = UNSET


class ProtectedQueryOutputDict(TypedDict):
    s3: NotRequired[ProtectedQueryS3OutputDict]
    member_list: NotRequired[list[ProtectedQuerySingleMemberOutputDict]]
    distribute: NotRequired[ProtectedQueryDistributeOutputDict]
