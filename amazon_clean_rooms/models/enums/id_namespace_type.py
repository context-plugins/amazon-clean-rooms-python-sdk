from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IdNamespaceType(str, Enum):
    """The ID namespace type for this ID namespace association."""

    SOURCE = "SOURCE"
    TARGET = "TARGET"

    __str__ = str.__str__


IdNamespaceTypeOrStr: TypeAlias = Annotated[IdNamespaceType | str, open_enum_validator(IdNamespaceType)]
