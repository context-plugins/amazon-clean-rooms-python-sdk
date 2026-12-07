from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AnalysisMethodAwsCleanRoomsServiceOperationsApi(str, Enum):
    """The analysis method for the schema. DIRECT_QUERY allows SQL queries to be run directly on this table. DIRECT_JOB
    allows PySpark jobs to be run directly on this table. MULTIPLE allows both SQL queries and PySpark jobs to be run
    directly on this table."""

    DIRECT_QUERY = "DIRECT_QUERY"
    DIRECT_JOB = "DIRECT_JOB"
    MULTIPLE = "MULTIPLE"

    __str__ = str.__str__


AnalysisMethodAwsCleanRoomsServiceOperationsApiOrStr: TypeAlias = Annotated[
    AnalysisMethodAwsCleanRoomsServiceOperationsApi | str,
    open_enum_validator(AnalysisMethodAwsCleanRoomsServiceOperationsApi),
]
