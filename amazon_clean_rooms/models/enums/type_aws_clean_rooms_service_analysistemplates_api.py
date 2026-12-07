from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsCleanRoomsServiceAnalysistemplatesApi(str, Enum):
    """The type of parameter."""

    SMALLINT = "SMALLINT"
    INTEGER = "INTEGER"
    BIGINT = "BIGINT"
    DECIMAL = "DECIMAL"
    REAL = "REAL"
    DOUBLE_PRECISION = "DOUBLE_PRECISION"
    BOOLEAN = "BOOLEAN"
    CHAR = "CHAR"
    VARCHAR = "VARCHAR"
    DATE = "DATE"
    TIMESTAMP = "TIMESTAMP"
    TIMESTAMPTZ = "TIMESTAMPTZ"
    TIME = "TIME"
    TIMETZ = "TIMETZ"
    VARBYTE = "VARBYTE"
    BINARY = "BINARY"
    BYTE = "BYTE"
    CHARACTER = "CHARACTER"
    DOUBLE = "DOUBLE"
    FLOAT = "FLOAT"
    INT = "INT"
    LONG = "LONG"
    NUMERIC = "NUMERIC"
    SHORT = "SHORT"
    STRING = "STRING"
    TIMESTAMP_LTZ = "TIMESTAMP_LTZ"
    TIMESTAMP_NTZ = "TIMESTAMP_NTZ"
    TINYINT = "TINYINT"

    __str__ = str.__str__


TypeAwsCleanRoomsServiceAnalysistemplatesApiOrStr: TypeAlias = Annotated[
    TypeAwsCleanRoomsServiceAnalysistemplatesApi | str,
    open_enum_validator(TypeAwsCleanRoomsServiceAnalysistemplatesApi),
]
