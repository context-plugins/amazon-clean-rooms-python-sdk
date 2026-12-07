from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PrivacyBudgetType(str, Enum):
    DIFFERENTIAL_PRIVACY = "DIFFERENTIAL_PRIVACY"
    ACCESS_BUDGET = "ACCESS_BUDGET"

    __str__ = str.__str__


PrivacyBudgetTypeOrStr: TypeAlias = Annotated[PrivacyBudgetType | str, open_enum_validator(PrivacyBudgetType)]
