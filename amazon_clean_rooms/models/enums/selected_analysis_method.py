from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SelectedAnalysisMethod(str, Enum):
    DIRECT_QUERY = "DIRECT_QUERY"
    DIRECT_JOB = "DIRECT_JOB"

    __str__ = str.__str__


SelectedAnalysisMethodOrStr: TypeAlias = Annotated[
    SelectedAnalysisMethod | str, open_enum_validator(SelectedAnalysisMethod)
]
