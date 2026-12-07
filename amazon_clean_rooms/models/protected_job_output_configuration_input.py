from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .protected_job_member_output_configuration_input import (
    ProtectedJobMemberOutputConfigurationInput,
    ProtectedJobMemberOutputConfigurationInputDict,
)


class ProtectedJobOutputConfigurationInput(SdkBaseModel):
    """Exactly one member is set."""

    member: Optional[ProtectedJobMemberOutputConfigurationInput] = UNSET


class ProtectedJobOutputConfigurationInputDict(TypedDict):
    member: NotRequired[ProtectedJobMemberOutputConfigurationInputDict]
