from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WorkerComputeConfigurationProperties(SdkBaseModel):
    """Exactly one member is set."""

    spark: Optional[dict[str, str]] = UNSET
    """The Spark configuration properties for SQL and PySpark workloads. This map contains key-value pairs that
    configure Apache Spark settings to optimize performance for your data processing jobs. You can specify up to 50
    Spark properties, with each key being 1-200 characters and each value being 0-500 characters. These properties allow
    you to adjust compute capacity for large datasets and complex workloads."""


class WorkerComputeConfigurationPropertiesDict(TypedDict):
    spark: NotRequired[dict[str, str]]
