from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .protected_job_s3_output_configuration_input import (
    ProtectedJobS3OutputConfigurationInput,
    ProtectedJobS3OutputConfigurationInputDict,
)


class MembershipProtectedJobOutputConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    s3: Optional[ProtectedJobS3OutputConfigurationInput] = UNSET


class MembershipProtectedJobOutputConfigurationDict(TypedDict):
    s3: NotRequired[ProtectedJobS3OutputConfigurationInputDict]
