from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ValueInheritedAdditionalAnalysesSource(str, Enum):
    """The additional analyses setting defined on the parent table."""

    ALLOWED = "ALLOWED"
    REQUIRED = "REQUIRED"
    NOT_ALLOWED = "NOT_ALLOWED"

    __str__ = str.__str__


ValueInheritedAdditionalAnalysesSourceOrStr: TypeAlias = Annotated[
    ValueInheritedAdditionalAnalysesSource | str, open_enum_validator(ValueInheritedAdditionalAnalysesSource)
]
