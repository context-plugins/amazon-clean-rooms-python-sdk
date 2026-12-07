from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .protected_job_s3_output import ProtectedJobS3Output, ProtectedJobS3OutputDict
from .protected_job_single_member_output import ProtectedJobSingleMemberOutput, ProtectedJobSingleMemberOutputDict


class ProtectedJobOutput(SdkBaseModel):
    """Exactly one member is set."""

    s3: Optional[ProtectedJobS3Output] = UNSET
    member_list: Optional[list[ProtectedJobSingleMemberOutput]] = Field(default=UNSET, alias="memberList")
    """The list of member Amazon Web Services account(s) that received the results of the job."""


class ProtectedJobOutputDict(TypedDict):
    s3: NotRequired[ProtectedJobS3OutputDict]
    member_list: NotRequired[list[ProtectedJobSingleMemberOutputDict]]
