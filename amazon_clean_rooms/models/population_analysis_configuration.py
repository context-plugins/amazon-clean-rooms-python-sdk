from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .population_analysis_sql_parameters import PopulationAnalysisSqlParameters, PopulationAnalysisSqlParametersDict


class PopulationAnalysisConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    sql_parameters: Optional[PopulationAnalysisSqlParameters] = Field(default=UNSET, alias="sqlParameters")


class PopulationAnalysisConfigurationDict(TypedDict):
    sql_parameters: NotRequired[PopulationAnalysisSqlParametersDict]
