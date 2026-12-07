from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SpecificationType(str, Enum):
    """The type of specification for this change."""

    MEMBER = "MEMBER"
    COLLABORATION = "COLLABORATION"

    __str__ = str.__str__


SpecificationTypeOrStr: TypeAlias = Annotated[SpecificationType | str, open_enum_validator(SpecificationType)]
