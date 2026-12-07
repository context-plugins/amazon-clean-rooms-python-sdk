from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AnalysisMethodConfiguredTableSummary(str, Enum):
    """The analysis method for the configured tables. DIRECT_QUERY allows SQL queries to be run directly on this table.
    DIRECT_JOB allows PySpark jobs to be run directly on this table. MULTIPLE allows both SQL queries and PySpark jobs
    to be run directly on this table."""

    DIRECT_QUERY = "DIRECT_QUERY"
    DIRECT_JOB = "DIRECT_JOB"
    MULTIPLE = "MULTIPLE"

    __str__ = str.__str__


AnalysisMethodConfiguredTableSummaryOrStr: TypeAlias = Annotated[
    AnalysisMethodConfiguredTableSummary | str, open_enum_validator(AnalysisMethodConfiguredTableSummary)
]
