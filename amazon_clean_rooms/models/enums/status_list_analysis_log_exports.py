from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListAnalysisLogExports(str, Enum):
    IN_PROGRESS = "IN_PROGRESS"
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusListAnalysisLogExportsOrStr: TypeAlias = Annotated[
    StatusListAnalysisLogExports | str, open_enum_validator(StatusListAnalysisLogExports)
]
