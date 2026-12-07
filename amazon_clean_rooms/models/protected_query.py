from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .compute_configuration import ComputeConfiguration, ComputeConfigurationDict
from .differential_privacy_parameters import DifferentialPrivacyParameters, DifferentialPrivacyParametersDict
from .protected_query_error import ProtectedQueryError, ProtectedQueryErrorDict
from .protected_query_result import ProtectedQueryResult, ProtectedQueryResultDict
from .protected_query_result_configuration import (
    ProtectedQueryResultConfiguration,
    ProtectedQueryResultConfigurationDict,
)
from .protected_query_sql_parameters import ProtectedQuerySqlParameters, ProtectedQuerySqlParametersDict
from .protected_query_statistics import ProtectedQueryStatistics, ProtectedQueryStatisticsDict


class ProtectedQuery(SdkBaseModel):
    id: str
    """The identifier for a protected query instance."""

    membership_id: str = Field(alias="membershipId")
    """The identifier for the membership."""

    membership_arn: str = Field(alias="membershipArn")
    """The ARN of the membership."""

    create_time: str = Field(alias="createTime")
    """The time at which the protected query was created."""

    sql_parameters: Optional[ProtectedQuerySqlParameters] = Field(default=UNSET, alias="sqlParameters")
    status: str
    """The status of the query."""

    result_configuration: Optional[ProtectedQueryResultConfiguration] = Field(
        default=UNSET, alias="resultConfiguration"
    )
    statistics: Optional[ProtectedQueryStatistics] = UNSET
    result: Optional[ProtectedQueryResult] = UNSET
    error: Optional[ProtectedQueryError] = UNSET
    differential_privacy: Optional[DifferentialPrivacyParameters] = Field(default=UNSET, alias="differentialPrivacy")
    compute_configuration: Optional[ComputeConfiguration] = Field(default=UNSET, alias="computeConfiguration")
    """Exactly one member is set."""

    query_compute_payer_account_id: Optional[str] = Field(default=UNSET, alias="queryComputePayerAccountId")
    """The account ID of the member that pays for the query compute costs."""


class ProtectedQueryDict(TypedDict):
    id: str
    membership_id: str
    membership_arn: str
    create_time: str
    sql_parameters: NotRequired[ProtectedQuerySqlParametersDict]
    status: str
    result_configuration: NotRequired[ProtectedQueryResultConfigurationDict]
    statistics: NotRequired[ProtectedQueryStatisticsDict]
    result: NotRequired[ProtectedQueryResultDict]
    error: NotRequired[ProtectedQueryErrorDict]
    differential_privacy: NotRequired[DifferentialPrivacyParametersDict]
    compute_configuration: NotRequired[ComputeConfigurationDict]
    query_compute_payer_account_id: NotRequired[str]
