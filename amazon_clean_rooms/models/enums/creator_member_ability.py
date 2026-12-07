from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CreatorMemberAbility(str, Enum):
    CAN_QUERY = "CAN_QUERY"
    CAN_RECEIVE_RESULTS = "CAN_RECEIVE_RESULTS"
    CAN_RUN_JOB = "CAN_RUN_JOB"
    CAN_EXPORT_QUERY_ANALYSIS_LOG = "CAN_EXPORT_QUERY_ANALYSIS_LOG"

    __str__ = str.__str__


CreatorMemberAbilityOrStr: TypeAlias = Annotated[CreatorMemberAbility | str, open_enum_validator(CreatorMemberAbility)]
