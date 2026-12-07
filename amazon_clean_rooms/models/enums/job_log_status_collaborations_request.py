from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class JobLogStatusCollaborationsRequest(str, Enum):
    """Specifies whether job logs are enabled for this collaboration. When ENABLED, Clean Rooms logs details about jobs
    run within this collaboration; those logs can be viewed in Amazon CloudWatch Logs. The default value is DISABLED."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


JobLogStatusCollaborationsRequestOrStr: TypeAlias = Annotated[
    JobLogStatusCollaborationsRequest | str, open_enum_validator(JobLogStatusCollaborationsRequest)
]
