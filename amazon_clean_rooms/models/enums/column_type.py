from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ColumnType(str, Enum):
    """The data type of the column, which determines how the synthetic data generation algorithm processes and
    synthesizes values for this column."""

    CATEGORICAL = "CATEGORICAL"
    NUMERICAL = "NUMERICAL"

    __str__ = str.__str__


ColumnTypeOrStr: TypeAlias = Annotated[ColumnType | str, open_enum_validator(ColumnType)]
