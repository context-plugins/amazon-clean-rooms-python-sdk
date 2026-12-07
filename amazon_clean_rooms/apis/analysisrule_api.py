from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_configured_table_analysis_rule_error import (
    CreateConfiguredTableAnalysisRuleErrorBody,
    create_configured_table_analysis_rule_error_mapper,
)
from ..errors.create_configured_table_association_analysis_rule_error import (
    CreateConfiguredTableAssociationAnalysisRuleErrorBody,
    create_configured_table_association_analysis_rule_error_mapper,
)
from ..errors.create_intermediate_table_analysis_rule_error import (
    CreateIntermediateTableAnalysisRuleErrorBody,
    create_intermediate_table_analysis_rule_error_mapper,
)
from ..errors.delete_configured_table_analysis_rule_error import (
    DeleteConfiguredTableAnalysisRuleErrorBody,
    delete_configured_table_analysis_rule_error_mapper,
)
from ..errors.delete_configured_table_association_analysis_rule_error import (
    DeleteConfiguredTableAssociationAnalysisRuleErrorBody,
    delete_configured_table_association_analysis_rule_error_mapper,
)
from ..errors.delete_intermediate_table_analysis_rule_error import (
    DeleteIntermediateTableAnalysisRuleErrorBody,
    delete_intermediate_table_analysis_rule_error_mapper,
)
from ..errors.get_configured_table_analysis_rule_error import (
    GetConfiguredTableAnalysisRuleErrorBody,
    get_configured_table_analysis_rule_error_mapper,
)
from ..errors.get_configured_table_association_analysis_rule_error import (
    GetConfiguredTableAssociationAnalysisRuleErrorBody,
    get_configured_table_association_analysis_rule_error_mapper,
)
from ..errors.get_intermediate_table_analysis_rule_error import (
    GetIntermediateTableAnalysisRuleErrorBody,
    get_intermediate_table_analysis_rule_error_mapper,
)
from ..errors.get_schema_analysis_rule_error import (
    GetSchemaAnalysisRuleErrorBody,
    get_schema_analysis_rule_error_mapper,
)
from ..errors.update_configured_table_analysis_rule_error import (
    UpdateConfiguredTableAnalysisRuleErrorBody,
    update_configured_table_analysis_rule_error_mapper,
)
from ..errors.update_configured_table_association_analysis_rule_error import (
    UpdateConfiguredTableAssociationAnalysisRuleErrorBody,
    update_configured_table_association_analysis_rule_error_mapper,
)
from ..errors.update_intermediate_table_analysis_rule_error import (
    UpdateIntermediateTableAnalysisRuleErrorBody,
    update_intermediate_table_analysis_rule_error_mapper,
)
from ..models.configured_tables_analysis_rule_request import (
    ConfiguredTablesAnalysisRuleRequest,
    ConfiguredTablesAnalysisRuleRequestDict,
)
from ..models.configured_tables_analysis_rule_request_update_configured_table_analysis_rule import (
    ConfiguredTablesAnalysisRuleRequestUpdateConfiguredTableAnalysisRule,
    ConfiguredTablesAnalysisRuleRequestUpdateConfiguredTableAnalysisRuleDict,
)
from ..models.create_configured_table_analysis_rule_output import CreateConfiguredTableAnalysisRuleOutput
from ..models.create_configured_table_association_analysis_rule_output import (
    CreateConfiguredTableAssociationAnalysisRuleOutput,
)
from ..models.create_intermediate_table_analysis_rule_output import CreateIntermediateTableAnalysisRuleOutput
from ..models.enums.analysis_rule_type_variant_urhsjb import AnalysisRuleTypeVariantUrhsjbOrStr
from ..models.enums.analysis_rule_type_without_aggregation import AnalysisRuleTypeWithoutAggregationOrStr
from ..models.enums.type_get_schema_analysis_rule import TypeGetSchemaAnalysisRuleOrStr
from ..models.get_configured_table_analysis_rule_output import GetConfiguredTableAnalysisRuleOutput
from ..models.get_configured_table_association_analysis_rule_output import (
    GetConfiguredTableAssociationAnalysisRuleOutput,
)
from ..models.get_intermediate_table_analysis_rule_output import GetIntermediateTableAnalysisRuleOutput
from ..models.get_schema_analysis_rule_output import GetSchemaAnalysisRuleOutput
from ..models.memberships_configured_table_associations_analysis_rule_analysis_rule_type_request import (
    MembershipsConfiguredTableAssociationsAnalysisRuleAnalysisRuleTypeRequest,
    MembershipsConfiguredTableAssociationsAnalysisRuleAnalysisRuleTypeRequestDict,
)
from ..models.memberships_configured_table_associations_analysis_rule_request import (
    MembershipsConfiguredTableAssociationsAnalysisRuleRequest,
    MembershipsConfiguredTableAssociationsAnalysisRuleRequestDict,
)
from ..models.memberships_intermediate_tables_analysis_rule_analysis_rule_type_request import (
    MembershipsIntermediateTablesAnalysisRuleAnalysisRuleTypeRequest,
    MembershipsIntermediateTablesAnalysisRuleAnalysisRuleTypeRequestDict,
)
from ..models.memberships_intermediate_tables_analysis_rule_request import (
    MembershipsIntermediateTablesAnalysisRuleRequest,
    MembershipsIntermediateTablesAnalysisRuleRequestDict,
)
from ..models.update_configured_table_analysis_rule_output import UpdateConfiguredTableAnalysisRuleOutput
from ..models.update_configured_table_association_analysis_rule_output import (
    UpdateConfiguredTableAssociationAnalysisRuleOutput,
)
from ..models.update_intermediate_table_analysis_rule_output import UpdateIntermediateTableAnalysisRuleOutput
from ..server.server import Server


class AnalysisruleApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AnalysisruleApiWithRawResponse(client, server, auth)

    def create_configured_table_analysis_rule(
        self,
        configured_table_identifier: str,
        *,
        body: ConfiguredTablesAnalysisRuleRequest | ConfiguredTablesAnalysisRuleRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateConfiguredTableAnalysisRuleOutput:
        """Creates a new analysis rule for a configured table. Currently, only one analysis rule can be created for a
        given configured table.

        Args:
            configured_table_identifier: The identifier for the configured table to create the analysis rule for.
                Currently accepts the configured table ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_configured_table_analysis_rule(
                configured_table_identifier, body=body, request_options=request_options
            ),
        )

    def create_configured_table_association_analysis_rule(
        self,
        membership_identifier: str,
        configured_table_association_identifier: str,
        *,
        body: (
            MembershipsConfiguredTableAssociationsAnalysisRuleRequest
            | MembershipsConfiguredTableAssociationsAnalysisRuleRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateConfiguredTableAssociationAnalysisRuleOutput:
        """Creates a new analysis rule for an associated configured table.

        Args:
            membership_identifier: A unique identifier for the membership that the configured table association belongs
                to. Currently accepts the membership ID.
            configured_table_association_identifier: The unique ID for the configured table association. Currently
                accepts the configured table association ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.create_configured_table_association_analysis_rule(
                membership_identifier,
                configured_table_association_identifier,
                body=body,
                request_options=request_options,
            ),
        )

    def create_intermediate_table_analysis_rule(
        self,
        membership_identifier: str,
        intermediate_table_identifier: str,
        *,
        body: (
            MembershipsIntermediateTablesAnalysisRuleRequest
            | MembershipsIntermediateTablesAnalysisRuleRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateIntermediateTableAnalysisRuleOutput:
        """Creates an analysis rule for an intermediate table. Only the CUSTOM analysis rule type is supported. Only the
        intermediate table owner can call this operation.

        Args:
            membership_identifier: The unique identifier of the membership that contains the intermediate table.
            intermediate_table_identifier: The unique identifier of the intermediate table for which to create the
                analysis rule.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_intermediate_table_analysis_rule(
                membership_identifier, intermediate_table_identifier, body=body, request_options=request_options
            ),
        )

    def delete_configured_table_analysis_rule(
        self,
        configured_table_identifier: str,
        analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a configured table analysis rule.

        Args:
            configured_table_identifier: The unique identifier for the configured table that the analysis rule applies
                to. Currently accepts the configured table ID.
            analysis_rule_type: The analysis rule type to be deleted. Configured table analysis rules are uniquely
                identified by their configured table identifier and analysis rule type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_configured_table_analysis_rule(
                configured_table_identifier, analysis_rule_type, request_options=request_options
            ),
        )

    def delete_configured_table_association_analysis_rule(
        self,
        membership_identifier: str,
        configured_table_association_identifier: str,
        analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes an analysis rule for a configured table association.

        Args:
            membership_identifier: A unique identifier for the membership that the configured table association belongs
                to. Currently accepts the membership ID.
            configured_table_association_identifier: The identiﬁer for the conﬁgured table association that's related to
                the analysis rule that you want to delete.
            analysis_rule_type: The type of the analysis rule that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_configured_table_association_analysis_rule(
                membership_identifier,
                configured_table_association_identifier,
                analysis_rule_type,
                request_options=request_options,
            ),
        )

    def delete_intermediate_table_analysis_rule(
        self,
        membership_identifier: str,
        intermediate_table_identifier: str,
        analysis_rule_type: AnalysisRuleTypeWithoutAggregationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes an analysis rule from an intermediate table. After the analysis rule is deleted, the intermediate
        table becomes unqueryable until a new analysis rule is attached. Only the intermediate table owner can call this
        operation.

        Args:
            membership_identifier: The unique identifier of the membership that contains the intermediate table.
            intermediate_table_identifier: The unique identifier of the intermediate table from which to delete the
                analysis rule.
            analysis_rule_type: The type of analysis rule to delete. Currently, only CUSTOM is supported.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_intermediate_table_analysis_rule(
                membership_identifier,
                intermediate_table_identifier,
                analysis_rule_type,
                request_options=request_options,
            ),
        )

    def get_configured_table_analysis_rule(
        self,
        configured_table_identifier: str,
        analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetConfiguredTableAnalysisRuleOutput:
        """Retrieves a configured table analysis rule.

        Args:
            configured_table_identifier: The unique identifier for the configured table to retrieve. Currently accepts
                the configured table ID.
            analysis_rule_type: The analysis rule to be retrieved. Configured table analysis rules are uniquely
                identified by their configured table identifier and analysis rule type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_configured_table_analysis_rule(
                configured_table_identifier, analysis_rule_type, request_options=request_options
            ),
        )

    def get_configured_table_association_analysis_rule(
        self,
        membership_identifier: str,
        configured_table_association_identifier: str,
        analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetConfiguredTableAssociationAnalysisRuleOutput:
        """Retrieves the analysis rule for a configured table association.

        Args:
            membership_identifier: A unique identifier for the membership that the configured table association belongs
                to. Currently accepts the membership ID.
            configured_table_association_identifier: The identiﬁer for the conﬁgured table association that's related to
                the analysis rule.
            analysis_rule_type: The type of analysis rule that you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_configured_table_association_analysis_rule(
                membership_identifier,
                configured_table_association_identifier,
                analysis_rule_type,
                request_options=request_options,
            ),
        )

    def get_intermediate_table_analysis_rule(
        self,
        membership_identifier: str,
        intermediate_table_identifier: str,
        analysis_rule_type: AnalysisRuleTypeWithoutAggregationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetIntermediateTableAnalysisRuleOutput:
        """Retrieves the analysis rule for an intermediate table.

        Args:
            membership_identifier: The unique identifier of the membership that contains the intermediate table.
            intermediate_table_identifier: The unique identifier of the intermediate table for which to retrieve the
                analysis rule.
            analysis_rule_type: The type of analysis rule to retrieve. Currently, only CUSTOM is supported.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_intermediate_table_analysis_rule(
                membership_identifier,
                intermediate_table_identifier,
                analysis_rule_type,
                request_options=request_options,
            ),
        )

    def get_schema_analysis_rule(
        self,
        collaboration_identifier: str,
        name: str,
        type_: TypeGetSchemaAnalysisRuleOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetSchemaAnalysisRuleOutput:
        """Retrieves a schema analysis rule.

        Args:
            collaboration_identifier: A unique identifier for the collaboration that the schema belongs to. Currently
                accepts a collaboration ID.
            name: The name of the schema to retrieve the analysis rule for.
            type_: The type of the schema analysis rule to retrieve. Schema analysis rules are uniquely identified by a
                combination of the collaboration, the schema name, and their type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_schema_analysis_rule(
                collaboration_identifier, name, type_, request_options=request_options
            ),
        )

    def update_configured_table_analysis_rule(
        self,
        configured_table_identifier: str,
        analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr,
        *,
        body: (
            ConfiguredTablesAnalysisRuleRequestUpdateConfiguredTableAnalysisRule
            | ConfiguredTablesAnalysisRuleRequestUpdateConfiguredTableAnalysisRuleDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateConfiguredTableAnalysisRuleOutput:
        """Updates a configured table analysis rule.

        Args:
            configured_table_identifier: The unique identifier for the configured table that the analysis rule applies
                to. Currently accepts the configured table ID.
            analysis_rule_type: The analysis rule type to be updated. Configured table analysis rules are uniquely
                identified by their configured table identifier and analysis rule type.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_configured_table_analysis_rule(
                configured_table_identifier, analysis_rule_type, body=body, request_options=request_options
            ),
        )

    def update_configured_table_association_analysis_rule(
        self,
        membership_identifier: str,
        configured_table_association_identifier: str,
        analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr,
        *,
        body: (
            MembershipsConfiguredTableAssociationsAnalysisRuleAnalysisRuleTypeRequest
            | MembershipsConfiguredTableAssociationsAnalysisRuleAnalysisRuleTypeRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateConfiguredTableAssociationAnalysisRuleOutput:
        """Updates the analysis rule for a configured table association.

        Args:
            membership_identifier: A unique identifier for the membership that the configured table association belongs
                to. Currently accepts the membership ID.
            configured_table_association_identifier: The identifier for the configured table association to update.
            analysis_rule_type: The analysis rule type that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_configured_table_association_analysis_rule(
                membership_identifier,
                configured_table_association_identifier,
                analysis_rule_type,
                body=body,
                request_options=request_options,
            ),
        )

    def update_intermediate_table_analysis_rule(
        self,
        membership_identifier: str,
        intermediate_table_identifier: str,
        analysis_rule_type: AnalysisRuleTypeWithoutAggregationOrStr,
        *,
        body: (
            MembershipsIntermediateTablesAnalysisRuleAnalysisRuleTypeRequest
            | MembershipsIntermediateTablesAnalysisRuleAnalysisRuleTypeRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateIntermediateTableAnalysisRuleOutput:
        """Updates the analysis rule policy for an intermediate table. Only the intermediate table owner can call this
        operation.

        Args:
            membership_identifier: The unique identifier of the membership that contains the intermediate table.
            intermediate_table_identifier: The unique identifier of the intermediate table for which to update the
                analysis rule.
            analysis_rule_type: The type of analysis rule to update. Currently, only CUSTOM is supported.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_intermediate_table_analysis_rule(
                membership_identifier,
                intermediate_table_identifier,
                analysis_rule_type,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AnalysisruleApiWithRawResponse:
        return self._with_raw_response


class AsyncAnalysisruleApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAnalysisruleApiWithRawResponse(client, server, auth)

    async def create_configured_table_analysis_rule(
        self,
        configured_table_identifier: str,
        *,
        body: ConfiguredTablesAnalysisRuleRequest | ConfiguredTablesAnalysisRuleRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateConfiguredTableAnalysisRuleOutput:
        """Creates a new analysis rule for a configured table. Currently, only one analysis rule can be created for a
        given configured table.

        Args:
            configured_table_identifier: The identifier for the configured table to create the analysis rule for.
                Currently accepts the configured table ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_configured_table_analysis_rule(
                configured_table_identifier, body=body, request_options=request_options
            ),
        )

    async def create_configured_table_association_analysis_rule(
        self,
        membership_identifier: str,
        configured_table_association_identifier: str,
        *,
        body: (
            MembershipsConfiguredTableAssociationsAnalysisRuleRequest
            | MembershipsConfiguredTableAssociationsAnalysisRuleRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateConfiguredTableAssociationAnalysisRuleOutput:
        """Creates a new analysis rule for an associated configured table.

        Args:
            membership_identifier: A unique identifier for the membership that the configured table association belongs
                to. Currently accepts the membership ID.
            configured_table_association_identifier: The unique ID for the configured table association. Currently
                accepts the configured table association ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.create_configured_table_association_analysis_rule(
                membership_identifier,
                configured_table_association_identifier,
                body=body,
                request_options=request_options,
            ),
        )

    async def create_intermediate_table_analysis_rule(
        self,
        membership_identifier: str,
        intermediate_table_identifier: str,
        *,
        body: (
            MembershipsIntermediateTablesAnalysisRuleRequest
            | MembershipsIntermediateTablesAnalysisRuleRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateIntermediateTableAnalysisRuleOutput:
        """Creates an analysis rule for an intermediate table. Only the CUSTOM analysis rule type is supported. Only the
        intermediate table owner can call this operation.

        Args:
            membership_identifier: The unique identifier of the membership that contains the intermediate table.
            intermediate_table_identifier: The unique identifier of the intermediate table for which to create the
                analysis rule.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_intermediate_table_analysis_rule(
                membership_identifier, intermediate_table_identifier, body=body, request_options=request_options
            ),
        )

    async def delete_configured_table_analysis_rule(
        self,
        configured_table_identifier: str,
        analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a configured table analysis rule.

        Args:
            configured_table_identifier: The unique identifier for the configured table that the analysis rule applies
                to. Currently accepts the configured table ID.
            analysis_rule_type: The analysis rule type to be deleted. Configured table analysis rules are uniquely
                identified by their configured table identifier and analysis rule type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_configured_table_analysis_rule(
                configured_table_identifier, analysis_rule_type, request_options=request_options
            ),
        )

    async def delete_configured_table_association_analysis_rule(
        self,
        membership_identifier: str,
        configured_table_association_identifier: str,
        analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes an analysis rule for a configured table association.

        Args:
            membership_identifier: A unique identifier for the membership that the configured table association belongs
                to. Currently accepts the membership ID.
            configured_table_association_identifier: The identiﬁer for the conﬁgured table association that's related to
                the analysis rule that you want to delete.
            analysis_rule_type: The type of the analysis rule that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_configured_table_association_analysis_rule(
                membership_identifier,
                configured_table_association_identifier,
                analysis_rule_type,
                request_options=request_options,
            ),
        )

    async def delete_intermediate_table_analysis_rule(
        self,
        membership_identifier: str,
        intermediate_table_identifier: str,
        analysis_rule_type: AnalysisRuleTypeWithoutAggregationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes an analysis rule from an intermediate table. After the analysis rule is deleted, the intermediate
        table becomes unqueryable until a new analysis rule is attached. Only the intermediate table owner can call this
        operation.

        Args:
            membership_identifier: The unique identifier of the membership that contains the intermediate table.
            intermediate_table_identifier: The unique identifier of the intermediate table from which to delete the
                analysis rule.
            analysis_rule_type: The type of analysis rule to delete. Currently, only CUSTOM is supported.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_intermediate_table_analysis_rule(
                membership_identifier,
                intermediate_table_identifier,
                analysis_rule_type,
                request_options=request_options,
            ),
        )

    async def get_configured_table_analysis_rule(
        self,
        configured_table_identifier: str,
        analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetConfiguredTableAnalysisRuleOutput:
        """Retrieves a configured table analysis rule.

        Args:
            configured_table_identifier: The unique identifier for the configured table to retrieve. Currently accepts
                the configured table ID.
            analysis_rule_type: The analysis rule to be retrieved. Configured table analysis rules are uniquely
                identified by their configured table identifier and analysis rule type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_configured_table_analysis_rule(
                configured_table_identifier, analysis_rule_type, request_options=request_options
            ),
        )

    async def get_configured_table_association_analysis_rule(
        self,
        membership_identifier: str,
        configured_table_association_identifier: str,
        analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetConfiguredTableAssociationAnalysisRuleOutput:
        """Retrieves the analysis rule for a configured table association.

        Args:
            membership_identifier: A unique identifier for the membership that the configured table association belongs
                to. Currently accepts the membership ID.
            configured_table_association_identifier: The identiﬁer for the conﬁgured table association that's related to
                the analysis rule.
            analysis_rule_type: The type of analysis rule that you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_configured_table_association_analysis_rule(
                membership_identifier,
                configured_table_association_identifier,
                analysis_rule_type,
                request_options=request_options,
            ),
        )

    async def get_intermediate_table_analysis_rule(
        self,
        membership_identifier: str,
        intermediate_table_identifier: str,
        analysis_rule_type: AnalysisRuleTypeWithoutAggregationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetIntermediateTableAnalysisRuleOutput:
        """Retrieves the analysis rule for an intermediate table.

        Args:
            membership_identifier: The unique identifier of the membership that contains the intermediate table.
            intermediate_table_identifier: The unique identifier of the intermediate table for which to retrieve the
                analysis rule.
            analysis_rule_type: The type of analysis rule to retrieve. Currently, only CUSTOM is supported.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_intermediate_table_analysis_rule(
                membership_identifier,
                intermediate_table_identifier,
                analysis_rule_type,
                request_options=request_options,
            ),
        )

    async def get_schema_analysis_rule(
        self,
        collaboration_identifier: str,
        name: str,
        type_: TypeGetSchemaAnalysisRuleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetSchemaAnalysisRuleOutput:
        """Retrieves a schema analysis rule.

        Args:
            collaboration_identifier: A unique identifier for the collaboration that the schema belongs to. Currently
                accepts a collaboration ID.
            name: The name of the schema to retrieve the analysis rule for.
            type_: The type of the schema analysis rule to retrieve. Schema analysis rules are uniquely identified by a
                combination of the collaboration, the schema name, and their type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_schema_analysis_rule(
                collaboration_identifier, name, type_, request_options=request_options
            ),
        )

    async def update_configured_table_analysis_rule(
        self,
        configured_table_identifier: str,
        analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr,
        *,
        body: (
            ConfiguredTablesAnalysisRuleRequestUpdateConfiguredTableAnalysisRule
            | ConfiguredTablesAnalysisRuleRequestUpdateConfiguredTableAnalysisRuleDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateConfiguredTableAnalysisRuleOutput:
        """Updates a configured table analysis rule.

        Args:
            configured_table_identifier: The unique identifier for the configured table that the analysis rule applies
                to. Currently accepts the configured table ID.
            analysis_rule_type: The analysis rule type to be updated. Configured table analysis rules are uniquely
                identified by their configured table identifier and analysis rule type.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_configured_table_analysis_rule(
                configured_table_identifier, analysis_rule_type, body=body, request_options=request_options
            ),
        )

    async def update_configured_table_association_analysis_rule(
        self,
        membership_identifier: str,
        configured_table_association_identifier: str,
        analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr,
        *,
        body: (
            MembershipsConfiguredTableAssociationsAnalysisRuleAnalysisRuleTypeRequest
            | MembershipsConfiguredTableAssociationsAnalysisRuleAnalysisRuleTypeRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateConfiguredTableAssociationAnalysisRuleOutput:
        """Updates the analysis rule for a configured table association.

        Args:
            membership_identifier: A unique identifier for the membership that the configured table association belongs
                to. Currently accepts the membership ID.
            configured_table_association_identifier: The identifier for the configured table association to update.
            analysis_rule_type: The analysis rule type that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_configured_table_association_analysis_rule(
                membership_identifier,
                configured_table_association_identifier,
                analysis_rule_type,
                body=body,
                request_options=request_options,
            ),
        )

    async def update_intermediate_table_analysis_rule(
        self,
        membership_identifier: str,
        intermediate_table_identifier: str,
        analysis_rule_type: AnalysisRuleTypeWithoutAggregationOrStr,
        *,
        body: (
            MembershipsIntermediateTablesAnalysisRuleAnalysisRuleTypeRequest
            | MembershipsIntermediateTablesAnalysisRuleAnalysisRuleTypeRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateIntermediateTableAnalysisRuleOutput:
        """Updates the analysis rule policy for an intermediate table. Only the intermediate table owner can call this
        operation.

        Args:
            membership_identifier: The unique identifier of the membership that contains the intermediate table.
            intermediate_table_identifier: The unique identifier of the intermediate table for which to update the
                analysis rule.
            analysis_rule_type: The type of analysis rule to update. Currently, only CUSTOM is supported.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_intermediate_table_analysis_rule(
                membership_identifier,
                intermediate_table_identifier,
                analysis_rule_type,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAnalysisruleApiWithRawResponse:
        return self._with_raw_response


class AnalysisruleApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_configured_table_analysis_rule(
        self,
        configured_table_identifier: str,
        *,
        body: ConfiguredTablesAnalysisRuleRequest | ConfiguredTablesAnalysisRuleRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateConfiguredTableAnalysisRuleOutput, CreateConfiguredTableAnalysisRuleErrorBody]:
        """Creates a new analysis rule for a configured table. Currently, only one analysis rule can be created for a
        given configured table.

        Args:
            configured_table_identifier: The identifier for the configured table to create the analysis rule for.
                Currently accepts the configured table ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/configuredTables/{configuredTableIdentifier}/analysisRule"),
            path_params=[param[str]("configuredTableIdentifier", configured_table_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConfiguredTablesAnalysisRuleRequest | ConfiguredTablesAnalysisRuleRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateConfiguredTableAnalysisRuleOutput],
            error_mapper=create_configured_table_analysis_rule_error_mapper,
            request_options=request_options,
        )

    def create_configured_table_association_analysis_rule(
        self,
        membership_identifier: str,
        configured_table_association_identifier: str,
        *,
        body: (
            MembershipsConfiguredTableAssociationsAnalysisRuleRequest
            | MembershipsConfiguredTableAssociationsAnalysisRuleRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        CreateConfiguredTableAssociationAnalysisRuleOutput, CreateConfiguredTableAssociationAnalysisRuleErrorBody
    ]:
        """Creates a new analysis rule for an associated configured table.

        Args:
            membership_identifier: A unique identifier for the membership that the configured table association belongs
                to. Currently accepts the membership ID.
            configured_table_association_identifier: The unique ID for the configured table association. Currently
                accepts the configured table association ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/configuredTableAssociations/{configuredTableAssociationIdentifier}/analysisRule",
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("configuredTableAssociationIdentifier", configured_table_association_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    MembershipsConfiguredTableAssociationsAnalysisRuleRequest
                    | MembershipsConfiguredTableAssociationsAnalysisRuleRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateConfiguredTableAssociationAnalysisRuleOutput],
            error_mapper=create_configured_table_association_analysis_rule_error_mapper,
            request_options=request_options,
        )

    def create_intermediate_table_analysis_rule(
        self,
        membership_identifier: str,
        intermediate_table_identifier: str,
        *,
        body: (
            MembershipsIntermediateTablesAnalysisRuleRequest
            | MembershipsIntermediateTablesAnalysisRuleRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateIntermediateTableAnalysisRuleOutput, CreateIntermediateTableAnalysisRuleErrorBody]:
        """Creates an analysis rule for an intermediate table. Only the CUSTOM analysis rule type is supported. Only the
        intermediate table owner can call this operation.

        Args:
            membership_identifier: The unique identifier of the membership that contains the intermediate table.
            intermediate_table_identifier: The unique identifier of the intermediate table for which to create the
                analysis rule.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/intermediateTables/{intermediateTableIdentifier}/analysisRule"
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("intermediateTableIdentifier", intermediate_table_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    MembershipsIntermediateTablesAnalysisRuleRequest
                    | MembershipsIntermediateTablesAnalysisRuleRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateIntermediateTableAnalysisRuleOutput],
            error_mapper=create_intermediate_table_analysis_rule_error_mapper,
            request_options=request_options,
        )

    def delete_configured_table_analysis_rule(
        self,
        configured_table_identifier: str,
        analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteConfiguredTableAnalysisRuleErrorBody]:
        """Deletes a configured table analysis rule.

        Args:
            configured_table_identifier: The unique identifier for the configured table that the analysis rule applies
                to. Currently accepts the configured table ID.
            analysis_rule_type: The analysis rule type to be deleted. Configured table analysis rules are uniquely
                identified by their configured table identifier and analysis rule type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/configuredTables/{configuredTableIdentifier}/analysisRule/{analysisRuleType}"
            ),
            path_params=[
                param[str]("configuredTableIdentifier", configured_table_identifier),
                param[AnalysisRuleTypeVariantUrhsjbOrStr]("analysisRuleType", analysis_rule_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_configured_table_analysis_rule_error_mapper,
            request_options=request_options,
        )

    def delete_configured_table_association_analysis_rule(
        self,
        membership_identifier: str,
        configured_table_association_identifier: str,
        analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteConfiguredTableAssociationAnalysisRuleErrorBody]:
        """Deletes an analysis rule for a configured table association.

        Args:
            membership_identifier: A unique identifier for the membership that the configured table association belongs
                to. Currently accepts the membership ID.
            configured_table_association_identifier: The identiﬁer for the conﬁgured table association that's related to
                the analysis rule that you want to delete.
            analysis_rule_type: The type of the analysis rule that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/configuredTableAssociations/{configuredTableAssociationIdentifier}/analysisRule/{analysisRuleType}",
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("configuredTableAssociationIdentifier", configured_table_association_identifier),
                param[AnalysisRuleTypeVariantUrhsjbOrStr]("analysisRuleType", analysis_rule_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_configured_table_association_analysis_rule_error_mapper,
            request_options=request_options,
        )

    def delete_intermediate_table_analysis_rule(
        self,
        membership_identifier: str,
        intermediate_table_identifier: str,
        analysis_rule_type: AnalysisRuleTypeWithoutAggregationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteIntermediateTableAnalysisRuleErrorBody]:
        """Deletes an analysis rule from an intermediate table. After the analysis rule is deleted, the intermediate
        table becomes unqueryable until a new analysis rule is attached. Only the intermediate table owner can call this
        operation.

        Args:
            membership_identifier: The unique identifier of the membership that contains the intermediate table.
            intermediate_table_identifier: The unique identifier of the intermediate table from which to delete the
                analysis rule.
            analysis_rule_type: The type of analysis rule to delete. Currently, only CUSTOM is supported.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/intermediateTables/{intermediateTableIdentifier}/analysisRule/{analysisRuleType}",
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("intermediateTableIdentifier", intermediate_table_identifier),
                param[AnalysisRuleTypeWithoutAggregationOrStr]("analysisRuleType", analysis_rule_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_intermediate_table_analysis_rule_error_mapper,
            request_options=request_options,
        )

    def get_configured_table_analysis_rule(
        self,
        configured_table_identifier: str,
        analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetConfiguredTableAnalysisRuleOutput, GetConfiguredTableAnalysisRuleErrorBody]:
        """Retrieves a configured table analysis rule.

        Args:
            configured_table_identifier: The unique identifier for the configured table to retrieve. Currently accepts
                the configured table ID.
            analysis_rule_type: The analysis rule to be retrieved. Configured table analysis rules are uniquely
                identified by their configured table identifier and analysis rule type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/configuredTables/{configuredTableIdentifier}/analysisRule/{analysisRuleType}"
            ),
            path_params=[
                param[str]("configuredTableIdentifier", configured_table_identifier),
                param[AnalysisRuleTypeVariantUrhsjbOrStr]("analysisRuleType", analysis_rule_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetConfiguredTableAnalysisRuleOutput],
            error_mapper=get_configured_table_analysis_rule_error_mapper,
            request_options=request_options,
        )

    def get_configured_table_association_analysis_rule(
        self,
        membership_identifier: str,
        configured_table_association_identifier: str,
        analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetConfiguredTableAssociationAnalysisRuleOutput, GetConfiguredTableAssociationAnalysisRuleErrorBody]:
        """Retrieves the analysis rule for a configured table association.

        Args:
            membership_identifier: A unique identifier for the membership that the configured table association belongs
                to. Currently accepts the membership ID.
            configured_table_association_identifier: The identiﬁer for the conﬁgured table association that's related to
                the analysis rule.
            analysis_rule_type: The type of analysis rule that you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/configuredTableAssociations/{configuredTableAssociationIdentifier}/analysisRule/{analysisRuleType}",
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("configuredTableAssociationIdentifier", configured_table_association_identifier),
                param[AnalysisRuleTypeVariantUrhsjbOrStr]("analysisRuleType", analysis_rule_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetConfiguredTableAssociationAnalysisRuleOutput],
            error_mapper=get_configured_table_association_analysis_rule_error_mapper,
            request_options=request_options,
        )

    def get_intermediate_table_analysis_rule(
        self,
        membership_identifier: str,
        intermediate_table_identifier: str,
        analysis_rule_type: AnalysisRuleTypeWithoutAggregationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetIntermediateTableAnalysisRuleOutput, GetIntermediateTableAnalysisRuleErrorBody]:
        """Retrieves the analysis rule for an intermediate table.

        Args:
            membership_identifier: The unique identifier of the membership that contains the intermediate table.
            intermediate_table_identifier: The unique identifier of the intermediate table for which to retrieve the
                analysis rule.
            analysis_rule_type: The type of analysis rule to retrieve. Currently, only CUSTOM is supported.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/intermediateTables/{intermediateTableIdentifier}/analysisRule/{analysisRuleType}",
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("intermediateTableIdentifier", intermediate_table_identifier),
                param[AnalysisRuleTypeWithoutAggregationOrStr]("analysisRuleType", analysis_rule_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetIntermediateTableAnalysisRuleOutput],
            error_mapper=get_intermediate_table_analysis_rule_error_mapper,
            request_options=request_options,
        )

    def get_schema_analysis_rule(
        self,
        collaboration_identifier: str,
        name: str,
        type_: TypeGetSchemaAnalysisRuleOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetSchemaAnalysisRuleOutput, GetSchemaAnalysisRuleErrorBody]:
        """Retrieves a schema analysis rule.

        Args:
            collaboration_identifier: A unique identifier for the collaboration that the schema belongs to. Currently
                accepts a collaboration ID.
            name: The name of the schema to retrieve the analysis rule for.
            type_: The type of the schema analysis rule to retrieve. Schema analysis rules are uniquely identified by a
                combination of the collaboration, the schema name, and their type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/collaborations/{collaborationIdentifier}/schemas/{name}/analysisRule/{type}"
            ),
            path_params=[
                param[str]("collaborationIdentifier", collaboration_identifier),
                param[str]("name", name),
                param[TypeGetSchemaAnalysisRuleOrStr]("type", type_),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSchemaAnalysisRuleOutput],
            error_mapper=get_schema_analysis_rule_error_mapper,
            request_options=request_options,
        )

    def update_configured_table_analysis_rule(
        self,
        configured_table_identifier: str,
        analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr,
        *,
        body: (
            ConfiguredTablesAnalysisRuleRequestUpdateConfiguredTableAnalysisRule
            | ConfiguredTablesAnalysisRuleRequestUpdateConfiguredTableAnalysisRuleDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateConfiguredTableAnalysisRuleOutput, UpdateConfiguredTableAnalysisRuleErrorBody]:
        """Updates a configured table analysis rule.

        Args:
            configured_table_identifier: The unique identifier for the configured table that the analysis rule applies
                to. Currently accepts the configured table ID.
            analysis_rule_type: The analysis rule type to be updated. Configured table analysis rules are uniquely
                identified by their configured table identifier and analysis rule type.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/configuredTables/{configuredTableIdentifier}/analysisRule/{analysisRuleType}"
            ),
            path_params=[
                param[str]("configuredTableIdentifier", configured_table_identifier),
                param[AnalysisRuleTypeVariantUrhsjbOrStr]("analysisRuleType", analysis_rule_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    ConfiguredTablesAnalysisRuleRequestUpdateConfiguredTableAnalysisRule
                    | ConfiguredTablesAnalysisRuleRequestUpdateConfiguredTableAnalysisRuleDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateConfiguredTableAnalysisRuleOutput],
            error_mapper=update_configured_table_analysis_rule_error_mapper,
            request_options=request_options,
        )

    def update_configured_table_association_analysis_rule(
        self,
        membership_identifier: str,
        configured_table_association_identifier: str,
        analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr,
        *,
        body: (
            MembershipsConfiguredTableAssociationsAnalysisRuleAnalysisRuleTypeRequest
            | MembershipsConfiguredTableAssociationsAnalysisRuleAnalysisRuleTypeRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        UpdateConfiguredTableAssociationAnalysisRuleOutput, UpdateConfiguredTableAssociationAnalysisRuleErrorBody
    ]:
        """Updates the analysis rule for a configured table association.

        Args:
            membership_identifier: A unique identifier for the membership that the configured table association belongs
                to. Currently accepts the membership ID.
            configured_table_association_identifier: The identifier for the configured table association to update.
            analysis_rule_type: The analysis rule type that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/configuredTableAssociations/{configuredTableAssociationIdentifier}/analysisRule/{analysisRuleType}",
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("configuredTableAssociationIdentifier", configured_table_association_identifier),
                param[AnalysisRuleTypeVariantUrhsjbOrStr]("analysisRuleType", analysis_rule_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    MembershipsConfiguredTableAssociationsAnalysisRuleAnalysisRuleTypeRequest
                    | MembershipsConfiguredTableAssociationsAnalysisRuleAnalysisRuleTypeRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateConfiguredTableAssociationAnalysisRuleOutput],
            error_mapper=update_configured_table_association_analysis_rule_error_mapper,
            request_options=request_options,
        )

    def update_intermediate_table_analysis_rule(
        self,
        membership_identifier: str,
        intermediate_table_identifier: str,
        analysis_rule_type: AnalysisRuleTypeWithoutAggregationOrStr,
        *,
        body: (
            MembershipsIntermediateTablesAnalysisRuleAnalysisRuleTypeRequest
            | MembershipsIntermediateTablesAnalysisRuleAnalysisRuleTypeRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateIntermediateTableAnalysisRuleOutput, UpdateIntermediateTableAnalysisRuleErrorBody]:
        """Updates the analysis rule policy for an intermediate table. Only the intermediate table owner can call this
        operation.

        Args:
            membership_identifier: The unique identifier of the membership that contains the intermediate table.
            intermediate_table_identifier: The unique identifier of the intermediate table for which to update the
                analysis rule.
            analysis_rule_type: The type of analysis rule to update. Currently, only CUSTOM is supported.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/intermediateTables/{intermediateTableIdentifier}/analysisRule/{analysisRuleType}",
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("intermediateTableIdentifier", intermediate_table_identifier),
                param[AnalysisRuleTypeWithoutAggregationOrStr]("analysisRuleType", analysis_rule_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    MembershipsIntermediateTablesAnalysisRuleAnalysisRuleTypeRequest
                    | MembershipsIntermediateTablesAnalysisRuleAnalysisRuleTypeRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateIntermediateTableAnalysisRuleOutput],
            error_mapper=update_intermediate_table_analysis_rule_error_mapper,
            request_options=request_options,
        )


class AsyncAnalysisruleApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_configured_table_analysis_rule(
        self,
        configured_table_identifier: str,
        *,
        body: ConfiguredTablesAnalysisRuleRequest | ConfiguredTablesAnalysisRuleRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateConfiguredTableAnalysisRuleOutput, CreateConfiguredTableAnalysisRuleErrorBody]:
        """Creates a new analysis rule for a configured table. Currently, only one analysis rule can be created for a
        given configured table.

        Args:
            configured_table_identifier: The identifier for the configured table to create the analysis rule for.
                Currently accepts the configured table ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/configuredTables/{configuredTableIdentifier}/analysisRule"),
            path_params=[param[str]("configuredTableIdentifier", configured_table_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConfiguredTablesAnalysisRuleRequest | ConfiguredTablesAnalysisRuleRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateConfiguredTableAnalysisRuleOutput],
            error_mapper=create_configured_table_analysis_rule_error_mapper,
            request_options=request_options,
        )

    async def create_configured_table_association_analysis_rule(
        self,
        membership_identifier: str,
        configured_table_association_identifier: str,
        *,
        body: (
            MembershipsConfiguredTableAssociationsAnalysisRuleRequest
            | MembershipsConfiguredTableAssociationsAnalysisRuleRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        CreateConfiguredTableAssociationAnalysisRuleOutput, CreateConfiguredTableAssociationAnalysisRuleErrorBody
    ]:
        """Creates a new analysis rule for an associated configured table.

        Args:
            membership_identifier: A unique identifier for the membership that the configured table association belongs
                to. Currently accepts the membership ID.
            configured_table_association_identifier: The unique ID for the configured table association. Currently
                accepts the configured table association ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/configuredTableAssociations/{configuredTableAssociationIdentifier}/analysisRule",
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("configuredTableAssociationIdentifier", configured_table_association_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    MembershipsConfiguredTableAssociationsAnalysisRuleRequest
                    | MembershipsConfiguredTableAssociationsAnalysisRuleRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateConfiguredTableAssociationAnalysisRuleOutput],
            error_mapper=create_configured_table_association_analysis_rule_error_mapper,
            request_options=request_options,
        )

    async def create_intermediate_table_analysis_rule(
        self,
        membership_identifier: str,
        intermediate_table_identifier: str,
        *,
        body: (
            MembershipsIntermediateTablesAnalysisRuleRequest
            | MembershipsIntermediateTablesAnalysisRuleRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateIntermediateTableAnalysisRuleOutput, CreateIntermediateTableAnalysisRuleErrorBody]:
        """Creates an analysis rule for an intermediate table. Only the CUSTOM analysis rule type is supported. Only the
        intermediate table owner can call this operation.

        Args:
            membership_identifier: The unique identifier of the membership that contains the intermediate table.
            intermediate_table_identifier: The unique identifier of the intermediate table for which to create the
                analysis rule.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/intermediateTables/{intermediateTableIdentifier}/analysisRule"
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("intermediateTableIdentifier", intermediate_table_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    MembershipsIntermediateTablesAnalysisRuleRequest
                    | MembershipsIntermediateTablesAnalysisRuleRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateIntermediateTableAnalysisRuleOutput],
            error_mapper=create_intermediate_table_analysis_rule_error_mapper,
            request_options=request_options,
        )

    async def delete_configured_table_analysis_rule(
        self,
        configured_table_identifier: str,
        analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteConfiguredTableAnalysisRuleErrorBody]:
        """Deletes a configured table analysis rule.

        Args:
            configured_table_identifier: The unique identifier for the configured table that the analysis rule applies
                to. Currently accepts the configured table ID.
            analysis_rule_type: The analysis rule type to be deleted. Configured table analysis rules are uniquely
                identified by their configured table identifier and analysis rule type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/configuredTables/{configuredTableIdentifier}/analysisRule/{analysisRuleType}"
            ),
            path_params=[
                param[str]("configuredTableIdentifier", configured_table_identifier),
                param[AnalysisRuleTypeVariantUrhsjbOrStr]("analysisRuleType", analysis_rule_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_configured_table_analysis_rule_error_mapper,
            request_options=request_options,
        )

    async def delete_configured_table_association_analysis_rule(
        self,
        membership_identifier: str,
        configured_table_association_identifier: str,
        analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteConfiguredTableAssociationAnalysisRuleErrorBody]:
        """Deletes an analysis rule for a configured table association.

        Args:
            membership_identifier: A unique identifier for the membership that the configured table association belongs
                to. Currently accepts the membership ID.
            configured_table_association_identifier: The identiﬁer for the conﬁgured table association that's related to
                the analysis rule that you want to delete.
            analysis_rule_type: The type of the analysis rule that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/configuredTableAssociations/{configuredTableAssociationIdentifier}/analysisRule/{analysisRuleType}",
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("configuredTableAssociationIdentifier", configured_table_association_identifier),
                param[AnalysisRuleTypeVariantUrhsjbOrStr]("analysisRuleType", analysis_rule_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_configured_table_association_analysis_rule_error_mapper,
            request_options=request_options,
        )

    async def delete_intermediate_table_analysis_rule(
        self,
        membership_identifier: str,
        intermediate_table_identifier: str,
        analysis_rule_type: AnalysisRuleTypeWithoutAggregationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteIntermediateTableAnalysisRuleErrorBody]:
        """Deletes an analysis rule from an intermediate table. After the analysis rule is deleted, the intermediate
        table becomes unqueryable until a new analysis rule is attached. Only the intermediate table owner can call this
        operation.

        Args:
            membership_identifier: The unique identifier of the membership that contains the intermediate table.
            intermediate_table_identifier: The unique identifier of the intermediate table from which to delete the
                analysis rule.
            analysis_rule_type: The type of analysis rule to delete. Currently, only CUSTOM is supported.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/intermediateTables/{intermediateTableIdentifier}/analysisRule/{analysisRuleType}",
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("intermediateTableIdentifier", intermediate_table_identifier),
                param[AnalysisRuleTypeWithoutAggregationOrStr]("analysisRuleType", analysis_rule_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_intermediate_table_analysis_rule_error_mapper,
            request_options=request_options,
        )

    async def get_configured_table_analysis_rule(
        self,
        configured_table_identifier: str,
        analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetConfiguredTableAnalysisRuleOutput, GetConfiguredTableAnalysisRuleErrorBody]:
        """Retrieves a configured table analysis rule.

        Args:
            configured_table_identifier: The unique identifier for the configured table to retrieve. Currently accepts
                the configured table ID.
            analysis_rule_type: The analysis rule to be retrieved. Configured table analysis rules are uniquely
                identified by their configured table identifier and analysis rule type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/configuredTables/{configuredTableIdentifier}/analysisRule/{analysisRuleType}"
            ),
            path_params=[
                param[str]("configuredTableIdentifier", configured_table_identifier),
                param[AnalysisRuleTypeVariantUrhsjbOrStr]("analysisRuleType", analysis_rule_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetConfiguredTableAnalysisRuleOutput],
            error_mapper=get_configured_table_analysis_rule_error_mapper,
            request_options=request_options,
        )

    async def get_configured_table_association_analysis_rule(
        self,
        membership_identifier: str,
        configured_table_association_identifier: str,
        analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetConfiguredTableAssociationAnalysisRuleOutput, GetConfiguredTableAssociationAnalysisRuleErrorBody]:
        """Retrieves the analysis rule for a configured table association.

        Args:
            membership_identifier: A unique identifier for the membership that the configured table association belongs
                to. Currently accepts the membership ID.
            configured_table_association_identifier: The identiﬁer for the conﬁgured table association that's related to
                the analysis rule.
            analysis_rule_type: The type of analysis rule that you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/configuredTableAssociations/{configuredTableAssociationIdentifier}/analysisRule/{analysisRuleType}",
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("configuredTableAssociationIdentifier", configured_table_association_identifier),
                param[AnalysisRuleTypeVariantUrhsjbOrStr]("analysisRuleType", analysis_rule_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetConfiguredTableAssociationAnalysisRuleOutput],
            error_mapper=get_configured_table_association_analysis_rule_error_mapper,
            request_options=request_options,
        )

    async def get_intermediate_table_analysis_rule(
        self,
        membership_identifier: str,
        intermediate_table_identifier: str,
        analysis_rule_type: AnalysisRuleTypeWithoutAggregationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetIntermediateTableAnalysisRuleOutput, GetIntermediateTableAnalysisRuleErrorBody]:
        """Retrieves the analysis rule for an intermediate table.

        Args:
            membership_identifier: The unique identifier of the membership that contains the intermediate table.
            intermediate_table_identifier: The unique identifier of the intermediate table for which to retrieve the
                analysis rule.
            analysis_rule_type: The type of analysis rule to retrieve. Currently, only CUSTOM is supported.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/intermediateTables/{intermediateTableIdentifier}/analysisRule/{analysisRuleType}",
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("intermediateTableIdentifier", intermediate_table_identifier),
                param[AnalysisRuleTypeWithoutAggregationOrStr]("analysisRuleType", analysis_rule_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetIntermediateTableAnalysisRuleOutput],
            error_mapper=get_intermediate_table_analysis_rule_error_mapper,
            request_options=request_options,
        )

    async def get_schema_analysis_rule(
        self,
        collaboration_identifier: str,
        name: str,
        type_: TypeGetSchemaAnalysisRuleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetSchemaAnalysisRuleOutput, GetSchemaAnalysisRuleErrorBody]:
        """Retrieves a schema analysis rule.

        Args:
            collaboration_identifier: A unique identifier for the collaboration that the schema belongs to. Currently
                accepts a collaboration ID.
            name: The name of the schema to retrieve the analysis rule for.
            type_: The type of the schema analysis rule to retrieve. Schema analysis rules are uniquely identified by a
                combination of the collaboration, the schema name, and their type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/collaborations/{collaborationIdentifier}/schemas/{name}/analysisRule/{type}"
            ),
            path_params=[
                param[str]("collaborationIdentifier", collaboration_identifier),
                param[str]("name", name),
                param[TypeGetSchemaAnalysisRuleOrStr]("type", type_),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSchemaAnalysisRuleOutput],
            error_mapper=get_schema_analysis_rule_error_mapper,
            request_options=request_options,
        )

    async def update_configured_table_analysis_rule(
        self,
        configured_table_identifier: str,
        analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr,
        *,
        body: (
            ConfiguredTablesAnalysisRuleRequestUpdateConfiguredTableAnalysisRule
            | ConfiguredTablesAnalysisRuleRequestUpdateConfiguredTableAnalysisRuleDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateConfiguredTableAnalysisRuleOutput, UpdateConfiguredTableAnalysisRuleErrorBody]:
        """Updates a configured table analysis rule.

        Args:
            configured_table_identifier: The unique identifier for the configured table that the analysis rule applies
                to. Currently accepts the configured table ID.
            analysis_rule_type: The analysis rule type to be updated. Configured table analysis rules are uniquely
                identified by their configured table identifier and analysis rule type.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/configuredTables/{configuredTableIdentifier}/analysisRule/{analysisRuleType}"
            ),
            path_params=[
                param[str]("configuredTableIdentifier", configured_table_identifier),
                param[AnalysisRuleTypeVariantUrhsjbOrStr]("analysisRuleType", analysis_rule_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    ConfiguredTablesAnalysisRuleRequestUpdateConfiguredTableAnalysisRule
                    | ConfiguredTablesAnalysisRuleRequestUpdateConfiguredTableAnalysisRuleDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateConfiguredTableAnalysisRuleOutput],
            error_mapper=update_configured_table_analysis_rule_error_mapper,
            request_options=request_options,
        )

    async def update_configured_table_association_analysis_rule(
        self,
        membership_identifier: str,
        configured_table_association_identifier: str,
        analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr,
        *,
        body: (
            MembershipsConfiguredTableAssociationsAnalysisRuleAnalysisRuleTypeRequest
            | MembershipsConfiguredTableAssociationsAnalysisRuleAnalysisRuleTypeRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        UpdateConfiguredTableAssociationAnalysisRuleOutput, UpdateConfiguredTableAssociationAnalysisRuleErrorBody
    ]:
        """Updates the analysis rule for a configured table association.

        Args:
            membership_identifier: A unique identifier for the membership that the configured table association belongs
                to. Currently accepts the membership ID.
            configured_table_association_identifier: The identifier for the configured table association to update.
            analysis_rule_type: The analysis rule type that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/configuredTableAssociations/{configuredTableAssociationIdentifier}/analysisRule/{analysisRuleType}",
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("configuredTableAssociationIdentifier", configured_table_association_identifier),
                param[AnalysisRuleTypeVariantUrhsjbOrStr]("analysisRuleType", analysis_rule_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    MembershipsConfiguredTableAssociationsAnalysisRuleAnalysisRuleTypeRequest
                    | MembershipsConfiguredTableAssociationsAnalysisRuleAnalysisRuleTypeRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateConfiguredTableAssociationAnalysisRuleOutput],
            error_mapper=update_configured_table_association_analysis_rule_error_mapper,
            request_options=request_options,
        )

    async def update_intermediate_table_analysis_rule(
        self,
        membership_identifier: str,
        intermediate_table_identifier: str,
        analysis_rule_type: AnalysisRuleTypeWithoutAggregationOrStr,
        *,
        body: (
            MembershipsIntermediateTablesAnalysisRuleAnalysisRuleTypeRequest
            | MembershipsIntermediateTablesAnalysisRuleAnalysisRuleTypeRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateIntermediateTableAnalysisRuleOutput, UpdateIntermediateTableAnalysisRuleErrorBody]:
        """Updates the analysis rule policy for an intermediate table. Only the intermediate table owner can call this
        operation.

        Args:
            membership_identifier: The unique identifier of the membership that contains the intermediate table.
            intermediate_table_identifier: The unique identifier of the intermediate table for which to update the
                analysis rule.
            analysis_rule_type: The type of analysis rule to update. Currently, only CUSTOM is supported.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/intermediateTables/{intermediateTableIdentifier}/analysisRule/{analysisRuleType}",
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("intermediateTableIdentifier", intermediate_table_identifier),
                param[AnalysisRuleTypeWithoutAggregationOrStr]("analysisRuleType", analysis_rule_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    MembershipsIntermediateTablesAnalysisRuleAnalysisRuleTypeRequest
                    | MembershipsIntermediateTablesAnalysisRuleAnalysisRuleTypeRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateIntermediateTableAnalysisRuleOutput],
            error_mapper=update_intermediate_table_analysis_rule_error_mapper,
            request_options=request_options,
        )
