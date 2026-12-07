from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class QueryLogStatus(str, Enum):
    """An indicator as to whether query logging has been enabled or disabled for the collaboration. When ENABLED, Clean
    Rooms logs details about queries run within this collaboration and those logs can be viewed in Amazon CloudWatch
    Logs. The default value is DISABLED."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


QueryLogStatusOrStr: TypeAlias = Annotated[QueryLogStatus | str, open_enum_validator(QueryLogStatus)]
