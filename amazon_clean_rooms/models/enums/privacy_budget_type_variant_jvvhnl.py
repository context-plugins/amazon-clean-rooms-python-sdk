from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PrivacyBudgetTypeVariantJvvhnl(str, Enum):
    """The type of the privacy budget template."""

    DIFFERENTIAL_PRIVACY = "DIFFERENTIAL_PRIVACY"
    ACCESS_BUDGET = "ACCESS_BUDGET"

    __str__ = str.__str__


PrivacyBudgetTypeVariantJvvhnlOrStr: TypeAlias = Annotated[
    PrivacyBudgetTypeVariantJvvhnl | str, open_enum_validator(PrivacyBudgetTypeVariantJvvhnl)
]
