from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AdditionalAnalyses(str, Enum):
    """An indicator as to whether additional analyses (such as Clean Rooms ML) can be applied to the output of the
    direct query."""

    ALLOWED = "ALLOWED"
    REQUIRED = "REQUIRED"
    NOT_ALLOWED = "NOT_ALLOWED"

    __str__ = str.__str__


AdditionalAnalysesOrStr: TypeAlias = Annotated[AdditionalAnalyses | str, open_enum_validator(AdditionalAnalyses)]
