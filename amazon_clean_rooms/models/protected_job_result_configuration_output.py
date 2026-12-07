from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .protected_job_output_configuration_output import (
    ProtectedJobOutputConfigurationOutput,
    ProtectedJobOutputConfigurationOutputDict,
)


class ProtectedJobResultConfigurationOutput(SdkBaseModel):
    output_configuration: ProtectedJobOutputConfigurationOutput = Field(alias="outputConfiguration")
    """Exactly one member is set."""


class ProtectedJobResultConfigurationOutputDict(TypedDict):
    output_configuration: ProtectedJobOutputConfigurationOutputDict
