from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ErrorMessageConfiguration(SdkBaseModel):
    type_: Literal["DETAILED"] = Field(default="DETAILED", alias="type")
    """The level of detail for error messages returned by the PySpark job. When set to DETAILED, error messages include
    more information to help troubleshoot issues with your PySpark job. Because this setting may expose sensitive data,
    it is recommended for development and testing environments."""


class ErrorMessageConfigurationDict(TypedDict):
    type_: Literal["DETAILED"]
