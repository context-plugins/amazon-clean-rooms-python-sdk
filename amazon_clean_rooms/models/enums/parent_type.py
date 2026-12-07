from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ParentType(str, Enum):
    """The type of dependency, either direct or indirect. A direct dependency is a table explicitly referenced in the
    stored query. An indirect dependency is a table referenced through another intermediate table."""

    DIRECT = "DIRECT"
    INDIRECT = "INDIRECT"

    __str__ = str.__str__


ParentTypeOrStr: TypeAlias = Annotated[ParentType | str, open_enum_validator(ParentType)]
