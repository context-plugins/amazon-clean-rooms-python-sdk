from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .protected_job_member_output_configuration_output import (
    ProtectedJobMemberOutputConfigurationOutput,
    ProtectedJobMemberOutputConfigurationOutputDict,
)
from .protected_job_s3_output_configuration_output import (
    ProtectedJobS3OutputConfigurationOutput,
    ProtectedJobS3OutputConfigurationOutputDict,
)


class ProtectedJobOutputConfigurationOutput(SdkBaseModel):
    """Exactly one member is set."""

    s3: Optional[ProtectedJobS3OutputConfigurationOutput] = UNSET
    member: Optional[ProtectedJobMemberOutputConfigurationOutput] = UNSET


class ProtectedJobOutputConfigurationOutputDict(TypedDict):
    s3: NotRequired[ProtectedJobS3OutputConfigurationOutputDict]
    member: NotRequired[ProtectedJobMemberOutputConfigurationOutputDict]
