from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CustomMlMemberAbility(str, Enum):
    CAN_RECEIVE_MODEL_OUTPUT = "CAN_RECEIVE_MODEL_OUTPUT"
    CAN_RECEIVE_INFERENCE_OUTPUT = "CAN_RECEIVE_INFERENCE_OUTPUT"

    __str__ = str.__str__


CustomMlMemberAbilityOrStr: TypeAlias = Annotated[
    CustomMlMemberAbility | str, open_enum_validator(CustomMlMemberAbility)
]
