from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .change_specification import ChangeSpecification, ChangeSpecificationDict
from .enums.specification_type_change_input import SpecificationTypeChangeInputOrStr


class ChangeInput(SdkBaseModel):
    specification_type: SpecificationTypeChangeInputOrStr = Field(alias="specificationType")
    """The type of specification for the change. Currently supports MEMBER for member-related changes."""

    specification: ChangeSpecification
    """Exactly one member is set."""


class ChangeInputDict(TypedDict):
    specification_type: SpecificationTypeChangeInputOrStr
    specification: ChangeSpecificationDict
