from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoRefreshMembershipsPrivacybudgettemplatesRequest(str, Enum):
    """How often the privacy budget refreshes. If you plan to regularly bring new data into the collaboration, you can
    use CALENDAR_MONTH to automatically get a new privacy budget for the collaboration every calendar month. Choosing
    this option allows arbitrary amounts of information to be revealed about rows of the data when repeatedly queries
    across refreshes. Avoid choosing this if the same rows will be repeatedly queried between privacy budget
    refreshes."""

    CALENDAR_MONTH = "CALENDAR_MONTH"
    NONE = "NONE"

    __str__ = str.__str__


AutoRefreshMembershipsPrivacybudgettemplatesRequestOrStr: TypeAlias = Annotated[
    AutoRefreshMembershipsPrivacybudgettemplatesRequest | str,
    open_enum_validator(AutoRefreshMembershipsPrivacybudgettemplatesRequest),
]
