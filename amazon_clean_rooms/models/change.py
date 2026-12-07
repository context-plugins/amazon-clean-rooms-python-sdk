from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .change_specification import ChangeSpecification, ChangeSpecificationDict
from .enums.specification_type import SpecificationTypeOrStr
from .enums.type_aws_clean_rooms_service_changerequests_api import TypeAwsCleanRoomsServiceChangerequestsApiOrStr


class Change(SdkBaseModel):
    specification_type: SpecificationTypeOrStr = Field(alias="specificationType")
    """The type of specification for this change."""

    specification: ChangeSpecification
    """Exactly one member is set."""

    types: list[TypeAwsCleanRoomsServiceChangerequestsApiOrStr]
    """The list of change types that were applied."""


class ChangeDict(TypedDict):
    specification_type: SpecificationTypeOrStr
    specification: ChangeSpecificationDict
    types: list[TypeAwsCleanRoomsServiceChangerequestsApiOrStr]
