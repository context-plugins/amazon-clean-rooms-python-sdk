from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Format(str, Enum):
    """The format of the analysis template."""

    SQL = "SQL"
    PYSPARK_1_0 = "PYSPARK_1_0"
    PYSPARK_2_0 = "PYSPARK_2_0"

    __str__ = str.__str__


FormatOrStr: TypeAlias = Annotated[Format | str, open_enum_validator(Format)]
