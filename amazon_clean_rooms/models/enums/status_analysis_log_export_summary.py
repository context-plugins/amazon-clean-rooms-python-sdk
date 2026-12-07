from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAnalysisLogExportSummary(str, Enum):
    """The status of the analysis log export. Possible values are: IN_PROGRESS – The export is currently running.
    SUCCESS – The export completed successfully. FAILED – The export failed."""

    IN_PROGRESS = "IN_PROGRESS"
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusAnalysisLogExportSummaryOrStr: TypeAlias = Annotated[
    StatusAnalysisLogExportSummary | str, open_enum_validator(StatusAnalysisLogExportSummary)
]
