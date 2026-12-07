from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AdditionalAnalysesConsolidatedPolicyList(str, Enum):
    """Additional analyses for the consolidated policy list."""

    ALLOWED = "ALLOWED"
    REQUIRED = "REQUIRED"
    NOT_ALLOWED = "NOT_ALLOWED"

    __str__ = str.__str__


AdditionalAnalysesConsolidatedPolicyListOrStr: TypeAlias = Annotated[
    AdditionalAnalysesConsolidatedPolicyList | str, open_enum_validator(AdditionalAnalysesConsolidatedPolicyList)
]
