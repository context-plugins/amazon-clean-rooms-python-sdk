from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FormatCollaborationAnalysisTemplate(str, Enum):
    """The format of the analysis template in the collaboration."""

    SQL = "SQL"
    PYSPARK_1_0 = "PYSPARK_1_0"
    PYSPARK_2_0 = "PYSPARK_2_0"

    __str__ = str.__str__


FormatCollaborationAnalysisTemplateOrStr: TypeAlias = Annotated[
    FormatCollaborationAnalysisTemplate | str, open_enum_validator(FormatCollaborationAnalysisTemplate)
]
