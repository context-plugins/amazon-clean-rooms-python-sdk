from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AnalysisRuleTypeVariantUrhsjb(str, Enum):
    AGGREGATION = "AGGREGATION"
    LIST = "LIST"
    CUSTOM = "CUSTOM"

    __str__ = str.__str__


AnalysisRuleTypeVariantUrhsjbOrStr: TypeAlias = Annotated[
    AnalysisRuleTypeVariantUrhsjb | str, open_enum_validator(AnalysisRuleTypeVariantUrhsjb)
]
