from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .intermediate_table_output_configuration import (
    IntermediateTableOutputConfiguration,
    IntermediateTableOutputConfigurationDict,
)
from .protected_query_distribute_output_configuration import (
    ProtectedQueryDistributeOutputConfiguration,
    ProtectedQueryDistributeOutputConfigurationDict,
)
from .protected_query_member_output_configuration import (
    ProtectedQueryMemberOutputConfiguration,
    ProtectedQueryMemberOutputConfigurationDict,
)
from .protected_query_s3_output_configuration import (
    ProtectedQueryS3OutputConfiguration,
    ProtectedQueryS3OutputConfigurationDict,
)


class ProtectedQueryOutputConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    s3: Optional[ProtectedQueryS3OutputConfiguration] = UNSET
    member: Optional[ProtectedQueryMemberOutputConfiguration] = UNSET
    distribute: Optional[ProtectedQueryDistributeOutputConfiguration] = UNSET
    intermediate_table: Optional[IntermediateTableOutputConfiguration] = Field(default=UNSET, alias="intermediateTable")


class ProtectedQueryOutputConfigurationDict(TypedDict):
    s3: NotRequired[ProtectedQueryS3OutputConfigurationDict]
    member: NotRequired[ProtectedQueryMemberOutputConfigurationDict]
    distribute: NotRequired[ProtectedQueryDistributeOutputConfigurationDict]
    intermediate_table: NotRequired[IntermediateTableOutputConfigurationDict]
