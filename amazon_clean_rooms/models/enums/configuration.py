from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Configuration(str, Enum):
    DIFFERENTIAL_PRIVACY = "DIFFERENTIAL_PRIVACY"

    __str__ = str.__str__


ConfigurationOrStr: TypeAlias = Annotated[Configuration | str, open_enum_validator(Configuration)]
