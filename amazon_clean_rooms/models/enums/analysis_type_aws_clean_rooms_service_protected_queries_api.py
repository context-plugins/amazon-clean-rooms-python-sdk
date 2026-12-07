from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AnalysisTypeAwsCleanRoomsServiceProtectedQueriesApi(str, Enum):
    """The type of analysis for the protected query. The results of the query can be analyzed directly (DIRECT_ANALYSIS)
    or used as input into additional analyses (ADDITIONAL_ANALYSIS), such as a query that is a seed for a lookalike ML
    model."""

    DIRECT_ANALYSIS = "DIRECT_ANALYSIS"
    ADDITIONAL_ANALYSIS = "ADDITIONAL_ANALYSIS"

    __str__ = str.__str__


AnalysisTypeAwsCleanRoomsServiceProtectedQueriesApiOrStr: TypeAlias = Annotated[
    AnalysisTypeAwsCleanRoomsServiceProtectedQueriesApi | str,
    open_enum_validator(AnalysisTypeAwsCleanRoomsServiceProtectedQueriesApi),
]
