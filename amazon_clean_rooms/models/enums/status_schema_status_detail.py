from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusSchemaStatusDetail(str, Enum):
    """The status of the schema, indicating if it is ready to query."""

    READY = "READY"
    NOT_READY = "NOT_READY"

    __str__ = str.__str__


StatusSchemaStatusDetailOrStr: TypeAlias = Annotated[
    StatusSchemaStatusDetail | str, open_enum_validator(StatusSchemaStatusDetail)
]
