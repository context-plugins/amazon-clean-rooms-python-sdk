from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.job_type import JobTypeOrStr


class MembershipsIdmappingtablesPopulateRequest(SdkBaseModel):
    job_type: Optional[JobTypeOrStr] = Field(default=UNSET, alias="jobType")
    """The job type of the rule-based ID mapping job. Valid values include: INCREMENTAL: Processes only new or changed
    data since the last job run. This is the default job type if the ID mapping workflow was created in Entity
    Resolution with incrementalRunConfig specified. BATCH: Processes all data from the input source, regardless of
    previous job runs. This is the default job type if the ID mapping workflow was created in Entity Resolution but
    incrementalRunConfig wasn't specified. DELETE_ONLY: Processes only deletion requests from BatchDeleteUniqueId, which
    is set in Entity Resolution. For more inf"""


class MembershipsIdmappingtablesPopulateRequestDict(TypedDict):
    job_type: NotRequired[JobTypeOrStr]
