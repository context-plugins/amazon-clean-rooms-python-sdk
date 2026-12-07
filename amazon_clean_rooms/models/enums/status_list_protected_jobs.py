from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListProtectedJobs(str, Enum):
    SUBMITTED = "SUBMITTED"
    STARTED = "STARTED"
    CANCELLED = "CANCELLED"
    CANCELLING = "CANCELLING"
    FAILED = "FAILED"
    SUCCESS = "SUCCESS"

    __str__ = str.__str__


StatusListProtectedJobsOrStr: TypeAlias = Annotated[
    StatusListProtectedJobs | str, open_enum_validator(StatusListProtectedJobs)
]
