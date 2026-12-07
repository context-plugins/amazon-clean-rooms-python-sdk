from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PrivacyBudgetTypeVariantBxxniv(str, Enum):
    """Specifies the type of the privacy budget template."""

    DIFFERENTIAL_PRIVACY = "DIFFERENTIAL_PRIVACY"
    ACCESS_BUDGET = "ACCESS_BUDGET"

    __str__ = str.__str__


PrivacyBudgetTypeVariantBxxnivOrStr: TypeAlias = Annotated[
    PrivacyBudgetTypeVariantBxxniv | str, open_enum_validator(PrivacyBudgetTypeVariantBxxniv)
]
