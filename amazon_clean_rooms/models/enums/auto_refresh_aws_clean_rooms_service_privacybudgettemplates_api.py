from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoRefreshAwsCleanRoomsServicePrivacybudgettemplatesApi(str, Enum):
    """Whether this individual budget parameter automatically refreshes when the budget period resets."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


AutoRefreshAwsCleanRoomsServicePrivacybudgettemplatesApiOrStr: TypeAlias = Annotated[
    AutoRefreshAwsCleanRoomsServicePrivacybudgettemplatesApi | str,
    open_enum_validator(AutoRefreshAwsCleanRoomsServicePrivacybudgettemplatesApi),
]
