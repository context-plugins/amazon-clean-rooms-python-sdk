from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TableType(str, Enum):
    """Type of the Configured Table DataSource, example: Glue, Snowflake, Athena, Databricks"""

    GLUE = "GLUE"
    SNOWFLAKE = "SNOWFLAKE"
    ATHENA = "ATHENA"
    DATABRICKS = "DATABRICKS"

    __str__ = str.__str__


TableTypeOrStr: TypeAlias = Annotated[TableType | str, open_enum_validator(TableType)]
