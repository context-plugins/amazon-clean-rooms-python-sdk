from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResultFormatProtectedJobS3OutputConfigurationInput(str, Enum):
    """The file format of the protected job results. If you don't specify a format, results are written as CSV."""

    CSV = "CSV"
    PARQUET = "PARQUET"

    __str__ = str.__str__


ResultFormatProtectedJobS3OutputConfigurationInputOrStr: TypeAlias = Annotated[
    ResultFormatProtectedJobS3OutputConfigurationInput | str,
    open_enum_validator(ResultFormatProtectedJobS3OutputConfigurationInput),
]
