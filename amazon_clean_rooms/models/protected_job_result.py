from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .protected_job_output import ProtectedJobOutput, ProtectedJobOutputDict


class ProtectedJobResult(SdkBaseModel):
    output: ProtectedJobOutput
    """Exactly one member is set."""


class ProtectedJobResultDict(TypedDict):
    output: ProtectedJobOutputDict
