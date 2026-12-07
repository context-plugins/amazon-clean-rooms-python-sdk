from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AnalyticsEngineVariantUiwegg(str, Enum):
    """The analytics engine. After July 16, 2025, the CLEAN_ROOMS_SQL parameter will no longer be available."""

    SPARK = "SPARK"
    CLEAN_ROOMS_SQL = "CLEAN_ROOMS_SQL"

    __str__ = str.__str__


AnalyticsEngineVariantUiweggOrStr: TypeAlias = Annotated[
    AnalyticsEngineVariantUiwegg | str, open_enum_validator(AnalyticsEngineVariantUiwegg)
]
