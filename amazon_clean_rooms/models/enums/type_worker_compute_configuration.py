from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeWorkerComputeConfiguration(str, Enum):
    """The worker compute configuration type."""

    CR_1_X = "CR.1X"
    CR_4_X = "CR.4X"
    CR_8_X = "CR.8X"

    __str__ = str.__str__


TypeWorkerComputeConfigurationOrStr: TypeAlias = Annotated[
    TypeWorkerComputeConfiguration | str, open_enum_validator(TypeWorkerComputeConfiguration)
]
