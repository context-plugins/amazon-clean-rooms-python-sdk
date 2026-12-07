from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .protected_job_output_configuration_input import (
    ProtectedJobOutputConfigurationInput,
    ProtectedJobOutputConfigurationInputDict,
)


class ProtectedJobResultConfigurationInput(SdkBaseModel):
    output_configuration: ProtectedJobOutputConfigurationInput = Field(alias="outputConfiguration")
    """Exactly one member is set."""


class ProtectedJobResultConfigurationInputDict(TypedDict):
    output_configuration: ProtectedJobOutputConfigurationInputDict
