from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .protected_query_s3_output import ProtectedQueryS3Output, ProtectedQueryS3OutputDict
from .protected_query_single_member_output import ProtectedQuerySingleMemberOutput, ProtectedQuerySingleMemberOutputDict


class ProtectedQueryDistributeOutput(SdkBaseModel):
    s3: Optional[ProtectedQueryS3Output] = UNSET
    member_list: Optional[list[ProtectedQuerySingleMemberOutput]] = Field(default=UNSET, alias="memberList")
    """Contains the output results for each member location specified in the distribute output configuration. Each entry
    provides details about the result distribution to a specific collaboration member."""


class ProtectedQueryDistributeOutputDict(TypedDict):
    s3: NotRequired[ProtectedQueryS3OutputDict]
    member_list: NotRequired[list[ProtectedQuerySingleMemberOutputDict]]
