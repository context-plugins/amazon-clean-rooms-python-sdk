from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AnalysisMethod(str, Enum):
    """The analysis method for the configured table. DIRECT_QUERY allows SQL queries to be run directly on this table.
    DIRECT_JOB allows PySpark jobs to be run directly on this table. MULTIPLE allows both SQL queries and PySpark jobs
    to be run directly on this table."""

    DIRECT_QUERY = "DIRECT_QUERY"
    DIRECT_JOB = "DIRECT_JOB"
    MULTIPLE = "MULTIPLE"

    __str__ = str.__str__


AnalysisMethodOrStr: TypeAlias = Annotated[AnalysisMethod | str, open_enum_validator(AnalysisMethod)]
