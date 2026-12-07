from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SpecificationTypeChangeInput(str, Enum):
    """The type of specification for the change. Currently supports MEMBER for member-related changes."""

    MEMBER = "MEMBER"
    COLLABORATION = "COLLABORATION"

    __str__ = str.__str__


SpecificationTypeChangeInputOrStr: TypeAlias = Annotated[
    SpecificationTypeChangeInput | str, open_enum_validator(SpecificationTypeChangeInput)
]
