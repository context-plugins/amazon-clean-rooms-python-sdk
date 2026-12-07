from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoApprovedChangeType(str, Enum):
    ADD_MEMBER = "ADD_MEMBER"
    GRANT_RECEIVE_RESULTS_ABILITY = "GRANT_RECEIVE_RESULTS_ABILITY"
    REVOKE_RECEIVE_RESULTS_ABILITY = "REVOKE_RECEIVE_RESULTS_ABILITY"
    GRANT_EXPORT_QUERY_ANALYSIS_LOG_ABILITY = "GRANT_EXPORT_QUERY_ANALYSIS_LOG_ABILITY"
    REVOKE_EXPORT_QUERY_ANALYSIS_LOG_ABILITY = "REVOKE_EXPORT_QUERY_ANALYSIS_LOG_ABILITY"

    __str__ = str.__str__


AutoApprovedChangeTypeOrStr: TypeAlias = Annotated[
    AutoApprovedChangeType | str, open_enum_validator(AutoApprovedChangeType)
]
