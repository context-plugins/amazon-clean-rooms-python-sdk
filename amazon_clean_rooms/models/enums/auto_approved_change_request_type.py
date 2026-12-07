from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoApprovedChangeRequestType(str, Enum):
    ADD_MEMBER = "ADD_MEMBER"
    GRANT_RECEIVE_RESULTS_ABILITY = "GRANT_RECEIVE_RESULTS_ABILITY"
    REVOKE_RECEIVE_RESULTS_ABILITY = "REVOKE_RECEIVE_RESULTS_ABILITY"
    GRANT_EXPORT_QUERY_ANALYSIS_LOG_ABILITY = "GRANT_EXPORT_QUERY_ANALYSIS_LOG_ABILITY"
    REVOKE_EXPORT_QUERY_ANALYSIS_LOG_ABILITY = "REVOKE_EXPORT_QUERY_ANALYSIS_LOG_ABILITY"

    __str__ = str.__str__


AutoApprovedChangeRequestTypeOrStr: TypeAlias = Annotated[
    AutoApprovedChangeRequestType | str, open_enum_validator(AutoApprovedChangeRequestType)
]
