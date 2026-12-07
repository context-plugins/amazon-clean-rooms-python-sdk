from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class JobLogStatus(str, Enum):
    """An indicator as to whether job logging has been enabled or disabled for the collaboration. When ENABLED, Clean
    Rooms logs details about jobs run within this collaboration and those logs can be viewed in Amazon CloudWatch Logs.
    The default value is DISABLED."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


JobLogStatusOrStr: TypeAlias = Annotated[JobLogStatus | str, open_enum_validator(JobLogStatus)]
