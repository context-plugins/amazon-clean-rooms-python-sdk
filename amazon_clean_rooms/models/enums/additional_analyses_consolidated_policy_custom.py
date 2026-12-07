from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AdditionalAnalysesConsolidatedPolicyCustom(str, Enum):
    """Additional analyses for the consolidated policy."""

    ALLOWED = "ALLOWED"
    REQUIRED = "REQUIRED"
    NOT_ALLOWED = "NOT_ALLOWED"

    __str__ = str.__str__


AdditionalAnalysesConsolidatedPolicyCustomOrStr: TypeAlias = Annotated[
    AdditionalAnalysesConsolidatedPolicyCustom | str, open_enum_validator(AdditionalAnalysesConsolidatedPolicyCustom)
]
