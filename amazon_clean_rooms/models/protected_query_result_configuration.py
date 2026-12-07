from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .protected_query_output_configuration import (
    ProtectedQueryOutputConfiguration,
    ProtectedQueryOutputConfigurationDict,
)


class ProtectedQueryResultConfiguration(SdkBaseModel):
    output_configuration: ProtectedQueryOutputConfiguration = Field(alias="outputConfiguration")
    """Exactly one member is set."""


class ProtectedQueryResultConfigurationDict(TypedDict):
    output_configuration: ProtectedQueryOutputConfigurationDict
