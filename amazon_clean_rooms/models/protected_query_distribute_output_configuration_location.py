from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .protected_query_member_output_configuration import (
    ProtectedQueryMemberOutputConfiguration,
    ProtectedQueryMemberOutputConfigurationDict,
)
from .protected_query_s3_output_configuration import (
    ProtectedQueryS3OutputConfiguration,
    ProtectedQueryS3OutputConfigurationDict,
)


class ProtectedQueryDistributeOutputConfigurationLocation(SdkBaseModel):
    """Exactly one member is set."""

    s3: Optional[ProtectedQueryS3OutputConfiguration] = UNSET
    member: Optional[ProtectedQueryMemberOutputConfiguration] = UNSET


class ProtectedQueryDistributeOutputConfigurationLocationDict(TypedDict):
    s3: NotRequired[ProtectedQueryS3OutputConfigurationDict]
    member: NotRequired[ProtectedQueryMemberOutputConfigurationDict]
