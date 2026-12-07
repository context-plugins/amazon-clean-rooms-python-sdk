from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .protected_job import ProtectedJob, ProtectedJobDict


class StartProtectedJobOutput(SdkBaseModel):
    protected_job: ProtectedJob = Field(alias="protectedJob")


class StartProtectedJobOutputDict(TypedDict):
    protected_job: ProtectedJobDict
