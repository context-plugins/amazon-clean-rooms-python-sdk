from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AnalyticsEngine(str, Enum):
    """The analytics engine for the collaboration. After July 16, 2025, the CLEAN_ROOMS_SQL parameter will no longer be
    available."""

    SPARK = "SPARK"
    CLEAN_ROOMS_SQL = "CLEAN_ROOMS_SQL"

    __str__ = str.__str__


AnalyticsEngineOrStr: TypeAlias = Annotated[AnalyticsEngine | str, open_enum_validator(AnalyticsEngine)]
