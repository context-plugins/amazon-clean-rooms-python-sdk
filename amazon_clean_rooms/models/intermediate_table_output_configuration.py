from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IntermediateTableOutputConfiguration(SdkBaseModel):
    id: str
    """The unique identifier of the intermediate table."""

    arn: str
    """The Amazon Resource Name (ARN) of the intermediate table."""

    name: str
    """The name of the intermediate table."""


class IntermediateTableOutputConfigurationDict(TypedDict):
    id: str
    arn: str
    name: str
