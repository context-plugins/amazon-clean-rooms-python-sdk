from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AggregationType(str, Enum):
    """The type of aggregation function that was run."""

    AVG = "AVG"
    COUNT = "COUNT"
    COUNT_DISTINCT = "COUNT_DISTINCT"
    SUM = "SUM"
    STDDEV = "STDDEV"

    __str__ = str.__str__


AggregationTypeOrStr: TypeAlias = Annotated[AggregationType | str, open_enum_validator(AggregationType)]
