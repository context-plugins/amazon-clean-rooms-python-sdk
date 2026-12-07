from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PrivacyBudgetTypeAwsCleanRoomsServicePrivacybudgettemplatesApi(str, Enum):
    """The type of privacy budget template."""

    DIFFERENTIAL_PRIVACY = "DIFFERENTIAL_PRIVACY"
    ACCESS_BUDGET = "ACCESS_BUDGET"

    __str__ = str.__str__


PrivacyBudgetTypeAwsCleanRoomsServicePrivacybudgettemplatesApiOrStr: TypeAlias = Annotated[
    PrivacyBudgetTypeAwsCleanRoomsServicePrivacybudgettemplatesApi | str,
    open_enum_validator(PrivacyBudgetTypeAwsCleanRoomsServicePrivacybudgettemplatesApi),
]
