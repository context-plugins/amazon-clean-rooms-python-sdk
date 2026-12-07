from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .protected_job_summary import ProtectedJobSummary, ProtectedJobSummaryDict


class ListProtectedJobsOutput(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that's used to fetch the next set of results."""

    protected_jobs: list[ProtectedJobSummary] = Field(alias="protectedJobs")
    """A list of protected job summaries."""


class ListProtectedJobsOutputDict(TypedDict):
    next_token: NotRequired[str]
    protected_jobs: list[ProtectedJobSummaryDict]
