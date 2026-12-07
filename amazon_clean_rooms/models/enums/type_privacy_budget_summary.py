from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypePrivacyBudgetSummary(str, Enum):
    """Specifies the type of the privacy budget."""

    DIFFERENTIAL_PRIVACY = "DIFFERENTIAL_PRIVACY"
    ACCESS_BUDGET = "ACCESS_BUDGET"

    __str__ = str.__str__


TypePrivacyBudgetSummaryOrStr: TypeAlias = Annotated[
    TypePrivacyBudgetSummary | str, open_enum_validator(TypePrivacyBudgetSummary)
]
