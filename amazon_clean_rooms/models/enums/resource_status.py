from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceStatus(str, Enum):
    """The current status of the child resource."""

    CREATED = "CREATED"
    POPULATE_STARTED = "POPULATE_STARTED"
    POPULATE_SUCCESS = "POPULATE_SUCCESS"
    POPULATE_FAILED = "POPULATE_FAILED"
    DISALLOWED_BY_DATA_PROVIDER = "DISALLOWED_BY_DATA_PROVIDER"
    BASE_TABLE_REMOVED = "BASE_TABLE_REMOVED"
    RETENTION_PERIOD_EXPIRED = "RETENTION_PERIOD_EXPIRED"

    __str__ = str.__str__


ResourceStatusOrStr: TypeAlias = Annotated[ResourceStatus | str, open_enum_validator(ResourceStatus)]
