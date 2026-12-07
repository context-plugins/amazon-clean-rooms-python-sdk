from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .validation_exception_field import ValidationExceptionField, ValidationExceptionFieldDict


class ValidationExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    reason: Optional[str] = UNSET
    """A reason code for the exception."""

    field_list: Optional[list[ValidationExceptionField]] = Field(default=UNSET, alias="fieldList")
    """Validation errors for specific input parameters."""


class ValidationExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    reason: NotRequired[str]
    field_list: NotRequired[list[ValidationExceptionFieldDict]]
