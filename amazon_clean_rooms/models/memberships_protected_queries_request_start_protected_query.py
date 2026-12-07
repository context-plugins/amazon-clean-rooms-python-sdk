from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .compute_configuration import ComputeConfiguration, ComputeConfigurationDict
from .protected_query_result_configuration import (
    ProtectedQueryResultConfiguration,
    ProtectedQueryResultConfigurationDict,
)
from .protected_query_sql_parameters import ProtectedQuerySqlParameters, ProtectedQuerySqlParametersDict


class MembershipsProtectedQueriesRequestStartProtectedQuery(SdkBaseModel):
    type_: str = Field(alias="type")
    """The type of the protected query to be started."""

    sql_parameters: ProtectedQuerySqlParameters = Field(alias="sqlParameters")
    result_configuration: Optional[ProtectedQueryResultConfiguration] = Field(
        default=UNSET, alias="resultConfiguration"
    )
    compute_configuration: Optional[ComputeConfiguration] = Field(default=UNSET, alias="computeConfiguration")
    """Exactly one member is set."""

    query_compute_payer_account_id: Optional[str] = Field(default=UNSET, alias="queryComputePayerAccountId")
    """The account ID of the member that pays for the query compute costs."""


class MembershipsProtectedQueriesRequestStartProtectedQueryDict(TypedDict):
    type_: str
    sql_parameters: ProtectedQuerySqlParametersDict
    result_configuration: NotRequired[ProtectedQueryResultConfigurationDict]
    compute_configuration: NotRequired[ComputeConfigurationDict]
    query_compute_payer_account_id: NotRequired[str]
