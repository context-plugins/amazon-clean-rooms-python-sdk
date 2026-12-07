from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResultFormat(str, Enum):
    """Intended file format of the result."""

    CSV = "CSV"
    PARQUET = "PARQUET"

    __str__ = str.__str__


ResultFormatOrStr: TypeAlias = Annotated[ResultFormat | str, open_enum_validator(ResultFormat)]
