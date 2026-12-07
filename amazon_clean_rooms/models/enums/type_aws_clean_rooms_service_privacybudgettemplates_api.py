from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsCleanRoomsServicePrivacybudgettemplatesApi(str, Enum):
    """The type of budget parameter being configured."""

    CALENDAR_DAY = "CALENDAR_DAY"
    CALENDAR_MONTH = "CALENDAR_MONTH"
    CALENDAR_WEEK = "CALENDAR_WEEK"
    LIFETIME = "LIFETIME"

    __str__ = str.__str__


TypeAwsCleanRoomsServicePrivacybudgettemplatesApiOrStr: TypeAlias = Annotated[
    TypeAwsCleanRoomsServicePrivacybudgettemplatesApi | str,
    open_enum_validator(TypeAwsCleanRoomsServicePrivacybudgettemplatesApi),
]
