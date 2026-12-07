from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class JobType(str, Enum):
    """The job type of the rule-based ID mapping job. Valid values include: INCREMENTAL: Processes only new or changed
    data since the last job run. This is the default job type if the ID mapping workflow was created in Entity
    Resolution with incrementalRunConfig specified. BATCH: Processes all data from the input source, regardless of
    previous job runs. This is the default job type if the ID mapping workflow was created in Entity Resolution but
    incrementalRunConfig wasn't specified. DELETE_ONLY: Processes only deletion requests from BatchDeleteUniqueId, which
    is set in Entity Resolution. For more inf"""

    BATCH = "BATCH"
    INCREMENTAL = "INCREMENTAL"
    DELETE_ONLY = "DELETE_ONLY"

    __str__ = str.__str__


JobTypeOrStr: TypeAlias = Annotated[JobType | str, open_enum_validator(JobType)]
