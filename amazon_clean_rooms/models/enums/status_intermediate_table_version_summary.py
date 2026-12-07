from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusIntermediateTableVersionSummary(str, Enum):
    """The status of the version."""

    POPULATE_STARTED = "POPULATE_STARTED"
    POPULATE_SUCCESS = "POPULATE_SUCCESS"
    POPULATE_FAILED = "POPULATE_FAILED"
    RETENTION_PERIOD_EXPIRED = "RETENTION_PERIOD_EXPIRED"

    __str__ = str.__str__


StatusIntermediateTableVersionSummaryOrStr: TypeAlias = Annotated[
    StatusIntermediateTableVersionSummary | str, open_enum_validator(StatusIntermediateTableVersionSummary)
]
