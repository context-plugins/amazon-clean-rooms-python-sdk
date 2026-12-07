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
from ..errors.batch_get_collaboration_analysis_template_error import (
    BatchGetCollaborationAnalysisTemplateErrorBody,
    batch_get_collaboration_analysis_template_error_mapper,
)
from ..errors.batch_get_schema_analysis_rule_error import (
    BatchGetSchemaAnalysisRuleErrorBody,
    batch_get_schema_analysis_rule_error_mapper,
)
from ..errors.batch_get_schema_error import BatchGetSchemaErrorBody, batch_get_schema_error_mapper
from ..errors.delete_member_error import DeleteMemberErrorBody, delete_member_error_mapper
from ..errors.disallow_intermediate_table_error import (
    DisallowIntermediateTableErrorBody,
    disallow_intermediate_table_error_mapper,
)
from ..errors.get_schema_error import GetSchemaErrorBody, get_schema_error_mapper
from ..errors.list_collaboration_privacy_budgets_error import (
    ListCollaborationPrivacyBudgetsErrorBody,
    list_collaboration_privacy_budgets_error_mapper,
)
from ..errors.list_intermediate_table_versions_error import (
    ListIntermediateTableVersionsErrorBody,
    list_intermediate_table_versions_error_mapper,
)
from ..errors.list_members_error import ListMembersErrorBody, list_members_error_mapper
from ..errors.list_privacy_budgets_error import ListPrivacyBudgetsErrorBody, list_privacy_budgets_error_mapper
from ..errors.list_schemas_error import ListSchemasErrorBody, list_schemas_error_mapper
from ..errors.populate_id_mapping_table_error import (
    PopulateIdMappingTableErrorBody,
    populate_id_mapping_table_error_mapper,
)
from ..errors.populate_intermediate_table_error import (
    PopulateIntermediateTableErrorBody,
    populate_intermediate_table_error_mapper,
)
from ..errors.preview_privacy_impact_error import PreviewPrivacyImpactErrorBody, preview_privacy_impact_error_mapper
from ..models.batch_get_collaboration_analysis_template_output import BatchGetCollaborationAnalysisTemplateOutput
from ..models.batch_get_schema_analysis_rule_output import BatchGetSchemaAnalysisRuleOutput
from ..models.batch_get_schema_output import BatchGetSchemaOutput
from ..models.collaborations_batch_analysistemplates_request import (
    CollaborationsBatchAnalysistemplatesRequest,
    CollaborationsBatchAnalysistemplatesRequestDict,
)
from ..models.collaborations_batch_schema_analysis_rule_request import (
    CollaborationsBatchSchemaAnalysisRuleRequest,
    CollaborationsBatchSchemaAnalysisRuleRequestDict,
)
from ..models.collaborations_batch_schema_request import (
    CollaborationsBatchSchemaRequest,
    CollaborationsBatchSchemaRequestDict,
)
from ..models.enums.privacy_budget_type import PrivacyBudgetTypeOrStr
from ..models.enums.schema_type import SchemaTypeOrStr
from ..models.get_schema_output import GetSchemaOutput
from ..models.list_collaboration_privacy_budgets_output import ListCollaborationPrivacyBudgetsOutput
from ..models.list_intermediate_table_versions_output import ListIntermediateTableVersionsOutput
from ..models.list_members_output import ListMembersOutput
from ..models.list_privacy_budgets_output import ListPrivacyBudgetsOutput
from ..models.list_schemas_output import ListSchemasOutput
from ..models.memberships_disallow_intermediate_table_request import (
    MembershipsDisallowIntermediateTableRequest,
    MembershipsDisallowIntermediateTableRequestDict,
)
from ..models.memberships_idmappingtables_populate_request import (
    MembershipsIdmappingtablesPopulateRequest,
    MembershipsIdmappingtablesPopulateRequestDict,
)
from ..models.memberships_intermediate_tables_populate_request import (
    MembershipsIntermediateTablesPopulateRequest,
    MembershipsIntermediateTablesPopulateRequestDict,
)
from ..models.memberships_previewprivacyimpact_request import (
    MembershipsPreviewprivacyimpactRequest,
    MembershipsPreviewprivacyimpactRequestDict,
)
from ..models.populate_id_mapping_table_output import PopulateIdMappingTableOutput
from ..models.populate_intermediate_table_output import PopulateIntermediateTableOutput
from ..models.preview_privacy_impact_output import PreviewPrivacyImpactOutput
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def batch_get_collaboration_analysis_template(
        self,
        collaboration_identifier: str,
        *,
        body: (
            CollaborationsBatchAnalysistemplatesRequest | CollaborationsBatchAnalysistemplatesRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchGetCollaborationAnalysisTemplateOutput:
        """Retrieves multiple analysis templates within a collaboration by their Amazon Resource Names (ARNs).

        Args:
            collaboration_identifier: A unique identifier for the collaboration that the analysis templates belong to.
                Currently accepts collaboration ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.batch_get_collaboration_analysis_template(
                collaboration_identifier, body=body, request_options=request_options
            ),
        )

    def batch_get_schema(
        self,
        collaboration_identifier: str,
        *,
        body: CollaborationsBatchSchemaRequest | CollaborationsBatchSchemaRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchGetSchemaOutput:
        """Retrieves multiple schemas by their identifiers.

        Args:
            collaboration_identifier: A unique identifier for the collaboration that the schemas belong to. Currently
                accepts collaboration ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.batch_get_schema(
                collaboration_identifier, body=body, request_options=request_options
            ),
        )

    def batch_get_schema_analysis_rule(
        self,
        collaboration_identifier: str,
        *,
        body: (
            CollaborationsBatchSchemaAnalysisRuleRequest | CollaborationsBatchSchemaAnalysisRuleRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchGetSchemaAnalysisRuleOutput:
        """Retrieves multiple analysis rule schemas.

        Args:
            collaboration_identifier: The unique identifier of the collaboration that contains the schema analysis rule.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.batch_get_schema_analysis_rule(
                collaboration_identifier, body=body, request_options=request_options
            ),
        )

    def delete_member(
        self, collaboration_identifier: str, account_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Removes the specified member from a collaboration. The removed member is placed in the Removed status and
        can't interact with the collaboration. The removed member's data is inaccessible to active members of the
        collaboration.

        Args:
            collaboration_identifier: The unique identifier for the associated collaboration.
            account_id: The account ID of the member to remove.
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
            self._with_raw_response.delete_member(collaboration_identifier, account_id, request_options=request_options)
        )

    def disallow_intermediate_table(
        self,
        membership_identifier: str,
        *,
        body: (
            MembershipsDisallowIntermediateTableRequest | MembershipsDisallowIntermediateTableRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Marks an intermediate table as invalid when it references the caller's base table. The data provider (base
        table owner) calls this operation, not the intermediate table owner. By default, the operation also marks all
        descendant intermediate tables as invalid.

        Args:
            membership_identifier: The unique identifier of the membership that contains the intermediate table to
                disallow.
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
            self._with_raw_response.disallow_intermediate_table(
                membership_identifier, body=body, request_options=request_options
            ),
        )

    def get_schema(
        self, collaboration_identifier: str, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetSchemaOutput:
        """Retrieves the schema for a relation within a collaboration.

        Args:
            collaboration_identifier: A unique identifier for the collaboration that the schema belongs to. Currently
                accepts a collaboration ID.
            name: The name of the relation to retrieve the schema for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_schema(collaboration_identifier, name, request_options=request_options)
        )

    def list_collaboration_privacy_budgets(
        self,
        collaboration_identifier: str,
        privacy_budget_type: PrivacyBudgetTypeOrStr,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        access_budget_resource_arn: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCollaborationPrivacyBudgetsOutput:
        """Returns an array that summarizes each privacy budget in a specified collaboration. The summary includes the
        collaboration ARN, creation time, creating account, and privacy budget details.

        Args:
            collaboration_identifier: A unique identifier for one of your collaborations.
            privacy_budget_type: Specifies the type of the privacy budget.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a ``nextToken`` even if the ``maxResults``
                value has not been met.
            next_token: The pagination token that's used to fetch the next set of results.
            access_budget_resource_arn: The Amazon Resource Name (ARN) of the Configured Table Association
                (ConfiguredTableAssociation) used to filter privacy budgets.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_collaboration_privacy_budgets(
                collaboration_identifier,
                privacy_budget_type,
                max_results=max_results,
                next_token=next_token,
                access_budget_resource_arn=access_budget_resource_arn,
                request_options=request_options,
            ),
        )

    def list_intermediate_table_versions(
        self,
        membership_identifier: str,
        intermediate_table_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListIntermediateTableVersionsOutput:
        """Lists the version history of an intermediate table. Each call to PopulateIntermediateTable creates a new
        version. We recommend using pagination to ensure that the operation returns quickly and successfully.

        Args:
            membership_identifier: The unique identifier of the membership that contains the intermediate table.
            intermediate_table_identifier: The unique identifier of the intermediate table for which to list versions.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a nextToken even if the maxResults value
                has not been met.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_intermediate_table_versions(
                membership_identifier,
                intermediate_table_identifier,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def list_members(
        self,
        collaboration_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListMembersOutput:
        """Lists all members within a collaboration.

        Args:
            collaboration_identifier: The identifier of the collaboration in which the members are listed.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a ``nextToken`` even if the ``maxResults``
                value has not been met.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_members(
                collaboration_identifier,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def list_privacy_budgets(
        self,
        membership_identifier: str,
        privacy_budget_type: PrivacyBudgetTypeOrStr,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        access_budget_resource_arn: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPrivacyBudgetsOutput:
        """Returns detailed information about the privacy budgets in a specified membership.

        Args:
            membership_identifier: A unique identifier for one of your memberships for a collaboration. The privacy
                budget is retrieved from the collaboration that this membership belongs to. Accepts a membership ID.
            privacy_budget_type: The privacy budget type.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a ``nextToken`` even if the ``maxResults``
                value has not been met.
            access_budget_resource_arn: The Amazon Resource Name (ARN) of the access budget resource to filter privacy
                budgets by.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_privacy_budgets(
                membership_identifier,
                privacy_budget_type,
                next_token=next_token,
                max_results=max_results,
                access_budget_resource_arn=access_budget_resource_arn,
                request_options=request_options,
            ),
        )

    def list_schemas(
        self,
        collaboration_identifier: str,
        *,
        schema_type: SchemaTypeOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSchemasOutput:
        """Lists the schemas for relations within a collaboration.

        Args:
            collaboration_identifier: A unique identifier for the collaboration that the schema belongs to. Currently
                accepts a collaboration ID.
            schema_type: If present, filter schemas by schema type.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a ``nextToken`` even if the ``maxResults``
                value has not been met.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_schemas(
                collaboration_identifier,
                schema_type=schema_type,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def populate_id_mapping_table(
        self,
        id_mapping_table_identifier: str,
        membership_identifier: str,
        *,
        body: MembershipsIdmappingtablesPopulateRequest | MembershipsIdmappingtablesPopulateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PopulateIdMappingTableOutput:
        """Defines the information that's necessary to populate an ID mapping table.

        Args:
            id_mapping_table_identifier: The unique identifier of the ID mapping table that you want to populate.
            membership_identifier: The unique identifier of the membership that contains the ID mapping table that you
                want to populate.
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
            self._with_raw_response.populate_id_mapping_table(
                id_mapping_table_identifier, membership_identifier, body=body, request_options=request_options
            ),
        )

    def populate_intermediate_table(
        self,
        intermediate_table_identifier: str,
        membership_identifier: str,
        *,
        body: (
            MembershipsIntermediateTablesPopulateRequest | MembershipsIntermediateTablesPopulateRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PopulateIntermediateTableOutput:
        """Runs the stored query of an intermediate table and makes the results available for querying. Each call
        creates a new version. Use GetProtectedQuery with the returned analysis ID to track progress. Only the
        intermediate table owner can call this operation.

        Args:
            intermediate_table_identifier: The unique identifier of the intermediate table to populate.
            membership_identifier: The unique identifier of the membership that contains the intermediate table.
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
            self._with_raw_response.populate_intermediate_table(
                intermediate_table_identifier, membership_identifier, body=body, request_options=request_options
            ),
        )

    def preview_privacy_impact(
        self,
        membership_identifier: str,
        *,
        body: MembershipsPreviewprivacyimpactRequest | MembershipsPreviewprivacyimpactRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PreviewPrivacyImpactOutput:
        """An estimate of the number of aggregation functions that the member who can query can run given epsilon and
        noise parameters.

        Args:
            membership_identifier: A unique identifier for one of your memberships for a collaboration. Accepts a
                membership ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.preview_privacy_impact(
                membership_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def batch_get_collaboration_analysis_template(
        self,
        collaboration_identifier: str,
        *,
        body: (
            CollaborationsBatchAnalysistemplatesRequest | CollaborationsBatchAnalysistemplatesRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchGetCollaborationAnalysisTemplateOutput:
        """Retrieves multiple analysis templates within a collaboration by their Amazon Resource Names (ARNs).

        Args:
            collaboration_identifier: A unique identifier for the collaboration that the analysis templates belong to.
                Currently accepts collaboration ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_get_collaboration_analysis_template(
                collaboration_identifier, body=body, request_options=request_options
            ),
        )

    async def batch_get_schema(
        self,
        collaboration_identifier: str,
        *,
        body: CollaborationsBatchSchemaRequest | CollaborationsBatchSchemaRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchGetSchemaOutput:
        """Retrieves multiple schemas by their identifiers.

        Args:
            collaboration_identifier: A unique identifier for the collaboration that the schemas belong to. Currently
                accepts collaboration ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_get_schema(
                collaboration_identifier, body=body, request_options=request_options
            ),
        )

    async def batch_get_schema_analysis_rule(
        self,
        collaboration_identifier: str,
        *,
        body: (
            CollaborationsBatchSchemaAnalysisRuleRequest | CollaborationsBatchSchemaAnalysisRuleRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchGetSchemaAnalysisRuleOutput:
        """Retrieves multiple analysis rule schemas.

        Args:
            collaboration_identifier: The unique identifier of the collaboration that contains the schema analysis rule.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_get_schema_analysis_rule(
                collaboration_identifier, body=body, request_options=request_options
            ),
        )

    async def delete_member(
        self,
        collaboration_identifier: str,
        account_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes the specified member from a collaboration. The removed member is placed in the Removed status and
        can't interact with the collaboration. The removed member's data is inaccessible to active members of the
        collaboration.

        Args:
            collaboration_identifier: The unique identifier for the associated collaboration.
            account_id: The account ID of the member to remove.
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
            await self._with_raw_response.delete_member(
                collaboration_identifier, account_id, request_options=request_options
            ),
        )

    async def disallow_intermediate_table(
        self,
        membership_identifier: str,
        *,
        body: (
            MembershipsDisallowIntermediateTableRequest | MembershipsDisallowIntermediateTableRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Marks an intermediate table as invalid when it references the caller's base table. The data provider (base
        table owner) calls this operation, not the intermediate table owner. By default, the operation also marks all
        descendant intermediate tables as invalid.

        Args:
            membership_identifier: The unique identifier of the membership that contains the intermediate table to
                disallow.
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
            await self._with_raw_response.disallow_intermediate_table(
                membership_identifier, body=body, request_options=request_options
            ),
        )

    async def get_schema(
        self, collaboration_identifier: str, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetSchemaOutput:
        """Retrieves the schema for a relation within a collaboration.

        Args:
            collaboration_identifier: A unique identifier for the collaboration that the schema belongs to. Currently
                accepts a collaboration ID.
            name: The name of the relation to retrieve the schema for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_schema(collaboration_identifier, name, request_options=request_options)
        )

    async def list_collaboration_privacy_budgets(
        self,
        collaboration_identifier: str,
        privacy_budget_type: PrivacyBudgetTypeOrStr,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        access_budget_resource_arn: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCollaborationPrivacyBudgetsOutput:
        """Returns an array that summarizes each privacy budget in a specified collaboration. The summary includes the
        collaboration ARN, creation time, creating account, and privacy budget details.

        Args:
            collaboration_identifier: A unique identifier for one of your collaborations.
            privacy_budget_type: Specifies the type of the privacy budget.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a ``nextToken`` even if the ``maxResults``
                value has not been met.
            next_token: The pagination token that's used to fetch the next set of results.
            access_budget_resource_arn: The Amazon Resource Name (ARN) of the Configured Table Association
                (ConfiguredTableAssociation) used to filter privacy budgets.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_collaboration_privacy_budgets(
                collaboration_identifier,
                privacy_budget_type,
                max_results=max_results,
                next_token=next_token,
                access_budget_resource_arn=access_budget_resource_arn,
                request_options=request_options,
            ),
        )

    async def list_intermediate_table_versions(
        self,
        membership_identifier: str,
        intermediate_table_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListIntermediateTableVersionsOutput:
        """Lists the version history of an intermediate table. Each call to PopulateIntermediateTable creates a new
        version. We recommend using pagination to ensure that the operation returns quickly and successfully.

        Args:
            membership_identifier: The unique identifier of the membership that contains the intermediate table.
            intermediate_table_identifier: The unique identifier of the intermediate table for which to list versions.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a nextToken even if the maxResults value
                has not been met.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_intermediate_table_versions(
                membership_identifier,
                intermediate_table_identifier,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def list_members(
        self,
        collaboration_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListMembersOutput:
        """Lists all members within a collaboration.

        Args:
            collaboration_identifier: The identifier of the collaboration in which the members are listed.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a ``nextToken`` even if the ``maxResults``
                value has not been met.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_members(
                collaboration_identifier,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def list_privacy_budgets(
        self,
        membership_identifier: str,
        privacy_budget_type: PrivacyBudgetTypeOrStr,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        access_budget_resource_arn: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPrivacyBudgetsOutput:
        """Returns detailed information about the privacy budgets in a specified membership.

        Args:
            membership_identifier: A unique identifier for one of your memberships for a collaboration. The privacy
                budget is retrieved from the collaboration that this membership belongs to. Accepts a membership ID.
            privacy_budget_type: The privacy budget type.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a ``nextToken`` even if the ``maxResults``
                value has not been met.
            access_budget_resource_arn: The Amazon Resource Name (ARN) of the access budget resource to filter privacy
                budgets by.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_privacy_budgets(
                membership_identifier,
                privacy_budget_type,
                next_token=next_token,
                max_results=max_results,
                access_budget_resource_arn=access_budget_resource_arn,
                request_options=request_options,
            ),
        )

    async def list_schemas(
        self,
        collaboration_identifier: str,
        *,
        schema_type: SchemaTypeOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSchemasOutput:
        """Lists the schemas for relations within a collaboration.

        Args:
            collaboration_identifier: A unique identifier for the collaboration that the schema belongs to. Currently
                accepts a collaboration ID.
            schema_type: If present, filter schemas by schema type.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a ``nextToken`` even if the ``maxResults``
                value has not been met.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_schemas(
                collaboration_identifier,
                schema_type=schema_type,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def populate_id_mapping_table(
        self,
        id_mapping_table_identifier: str,
        membership_identifier: str,
        *,
        body: MembershipsIdmappingtablesPopulateRequest | MembershipsIdmappingtablesPopulateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PopulateIdMappingTableOutput:
        """Defines the information that's necessary to populate an ID mapping table.

        Args:
            id_mapping_table_identifier: The unique identifier of the ID mapping table that you want to populate.
            membership_identifier: The unique identifier of the membership that contains the ID mapping table that you
                want to populate.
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
            await self._with_raw_response.populate_id_mapping_table(
                id_mapping_table_identifier, membership_identifier, body=body, request_options=request_options
            ),
        )

    async def populate_intermediate_table(
        self,
        intermediate_table_identifier: str,
        membership_identifier: str,
        *,
        body: (
            MembershipsIntermediateTablesPopulateRequest | MembershipsIntermediateTablesPopulateRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PopulateIntermediateTableOutput:
        """Runs the stored query of an intermediate table and makes the results available for querying. Each call
        creates a new version. Use GetProtectedQuery with the returned analysis ID to track progress. Only the
        intermediate table owner can call this operation.

        Args:
            intermediate_table_identifier: The unique identifier of the intermediate table to populate.
            membership_identifier: The unique identifier of the membership that contains the intermediate table.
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
            await self._with_raw_response.populate_intermediate_table(
                intermediate_table_identifier, membership_identifier, body=body, request_options=request_options
            ),
        )

    async def preview_privacy_impact(
        self,
        membership_identifier: str,
        *,
        body: MembershipsPreviewprivacyimpactRequest | MembershipsPreviewprivacyimpactRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PreviewPrivacyImpactOutput:
        """An estimate of the number of aggregation functions that the member who can query can run given epsilon and
        noise parameters.

        Args:
            membership_identifier: A unique identifier for one of your memberships for a collaboration. Accepts a
                membership ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.preview_privacy_impact(
                membership_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_get_collaboration_analysis_template(
        self,
        collaboration_identifier: str,
        *,
        body: (
            CollaborationsBatchAnalysistemplatesRequest | CollaborationsBatchAnalysistemplatesRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetCollaborationAnalysisTemplateOutput, BatchGetCollaborationAnalysisTemplateErrorBody]:
        """Retrieves multiple analysis templates within a collaboration by their Amazon Resource Names (ARNs).

        Args:
            collaboration_identifier: A unique identifier for the collaboration that the analysis templates belong to.
                Currently accepts collaboration ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/collaborations/{collaborationIdentifier}/batch-analysistemplates"),
            path_params=[param[str]("collaborationIdentifier", collaboration_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                CollaborationsBatchAnalysistemplatesRequest | CollaborationsBatchAnalysistemplatesRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchGetCollaborationAnalysisTemplateOutput],
            error_mapper=batch_get_collaboration_analysis_template_error_mapper,
            request_options=request_options,
        )

    def batch_get_schema(
        self,
        collaboration_identifier: str,
        *,
        body: CollaborationsBatchSchemaRequest | CollaborationsBatchSchemaRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetSchemaOutput, BatchGetSchemaErrorBody]:
        """Retrieves multiple schemas by their identifiers.

        Args:
            collaboration_identifier: A unique identifier for the collaboration that the schemas belong to. Currently
                accepts collaboration ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/collaborations/{collaborationIdentifier}/batch-schema"),
            path_params=[param[str]("collaborationIdentifier", collaboration_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CollaborationsBatchSchemaRequest | CollaborationsBatchSchemaRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchGetSchemaOutput],
            error_mapper=batch_get_schema_error_mapper,
            request_options=request_options,
        )

    def batch_get_schema_analysis_rule(
        self,
        collaboration_identifier: str,
        *,
        body: (
            CollaborationsBatchSchemaAnalysisRuleRequest | CollaborationsBatchSchemaAnalysisRuleRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetSchemaAnalysisRuleOutput, BatchGetSchemaAnalysisRuleErrorBody]:
        """Retrieves multiple analysis rule schemas.

        Args:
            collaboration_identifier: The unique identifier of the collaboration that contains the schema analysis rule.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/collaborations/{collaborationIdentifier}/batch-schema-analysis-rule"),
            path_params=[param[str]("collaborationIdentifier", collaboration_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                CollaborationsBatchSchemaAnalysisRuleRequest | CollaborationsBatchSchemaAnalysisRuleRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchGetSchemaAnalysisRuleOutput],
            error_mapper=batch_get_schema_analysis_rule_error_mapper,
            request_options=request_options,
        )

    def delete_member(
        self, collaboration_identifier: str, account_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteMemberErrorBody]:
        """Removes the specified member from a collaboration. The removed member is placed in the Removed status and
        can't interact with the collaboration. The removed member's data is inaccessible to active members of the
        collaboration.

        Args:
            collaboration_identifier: The unique identifier for the associated collaboration.
            account_id: The account ID of the member to remove.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/collaborations/{collaborationIdentifier}/member/{accountId}"),
            path_params=[
                param[str]("collaborationIdentifier", collaboration_identifier),
                param[str]("accountId", account_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_member_error_mapper,
            request_options=request_options,
        )

    def disallow_intermediate_table(
        self,
        membership_identifier: str,
        *,
        body: (
            MembershipsDisallowIntermediateTableRequest | MembershipsDisallowIntermediateTableRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisallowIntermediateTableErrorBody]:
        """Marks an intermediate table as invalid when it references the caller's base table. The data provider (base
        table owner) calls this operation, not the intermediate table owner. By default, the operation also marks all
        descendant intermediate tables as invalid.

        Args:
            membership_identifier: The unique identifier of the membership that contains the intermediate table to
                disallow.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memberships/{membershipIdentifier}/disallowIntermediateTable"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                MembershipsDisallowIntermediateTableRequest | MembershipsDisallowIntermediateTableRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disallow_intermediate_table_error_mapper,
            request_options=request_options,
        )

    def get_schema(
        self, collaboration_identifier: str, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetSchemaOutput, GetSchemaErrorBody]:
        """Retrieves the schema for a relation within a collaboration.

        Args:
            collaboration_identifier: A unique identifier for the collaboration that the schema belongs to. Currently
                accepts a collaboration ID.
            name: The name of the relation to retrieve the schema for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/collaborations/{collaborationIdentifier}/schemas/{name}"),
            path_params=[param[str]("collaborationIdentifier", collaboration_identifier), param[str]("name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSchemaOutput],
            error_mapper=get_schema_error_mapper,
            request_options=request_options,
        )

    def list_collaboration_privacy_budgets(
        self,
        collaboration_identifier: str,
        privacy_budget_type: PrivacyBudgetTypeOrStr,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        access_budget_resource_arn: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCollaborationPrivacyBudgetsOutput, ListCollaborationPrivacyBudgetsErrorBody]:
        """Returns an array that summarizes each privacy budget in a specified collaboration. The summary includes the
        collaboration ARN, creation time, creating account, and privacy budget details.

        Args:
            collaboration_identifier: A unique identifier for one of your collaborations.
            privacy_budget_type: Specifies the type of the privacy budget.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a ``nextToken`` even if the ``maxResults``
                value has not been met.
            next_token: The pagination token that's used to fetch the next set of results.
            access_budget_resource_arn: The Amazon Resource Name (ARN) of the Configured Table Association
                (ConfiguredTableAssociation) used to filter privacy budgets.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/collaborations/{collaborationIdentifier}/privacybudgets"),
            path_params=[param[str]("collaborationIdentifier", collaboration_identifier)],
            query_params=[
                param[PrivacyBudgetTypeOrStr]("privacyBudgetType", privacy_budget_type),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("accessBudgetResourceArn", access_budget_resource_arn),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCollaborationPrivacyBudgetsOutput],
            error_mapper=list_collaboration_privacy_budgets_error_mapper,
            request_options=request_options,
        )

    def list_intermediate_table_versions(
        self,
        membership_identifier: str,
        intermediate_table_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIntermediateTableVersionsOutput, ListIntermediateTableVersionsErrorBody]:
        """Lists the version history of an intermediate table. Each call to PopulateIntermediateTable creates a new
        version. We recommend using pagination to ensure that the operation returns quickly and successfully.

        Args:
            membership_identifier: The unique identifier of the membership that contains the intermediate table.
            intermediate_table_identifier: The unique identifier of the intermediate table for which to list versions.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a nextToken even if the maxResults value
                has not been met.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/intermediateTables/{intermediateTableIdentifier}/versions"
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("intermediateTableIdentifier", intermediate_table_identifier),
            ],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListIntermediateTableVersionsOutput],
            error_mapper=list_intermediate_table_versions_error_mapper,
            request_options=request_options,
        )

    def list_members(
        self,
        collaboration_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMembersOutput, ListMembersErrorBody]:
        """Lists all members within a collaboration.

        Args:
            collaboration_identifier: The identifier of the collaboration in which the members are listed.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a ``nextToken`` even if the ``maxResults``
                value has not been met.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/collaborations/{collaborationIdentifier}/members"),
            path_params=[param[str]("collaborationIdentifier", collaboration_identifier)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListMembersOutput],
            error_mapper=list_members_error_mapper,
            request_options=request_options,
        )

    def list_privacy_budgets(
        self,
        membership_identifier: str,
        privacy_budget_type: PrivacyBudgetTypeOrStr,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        access_budget_resource_arn: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPrivacyBudgetsOutput, ListPrivacyBudgetsErrorBody]:
        """Returns detailed information about the privacy budgets in a specified membership.

        Args:
            membership_identifier: A unique identifier for one of your memberships for a collaboration. The privacy
                budget is retrieved from the collaboration that this membership belongs to. Accepts a membership ID.
            privacy_budget_type: The privacy budget type.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a ``nextToken`` even if the ``maxResults``
                value has not been met.
            access_budget_resource_arn: The Amazon Resource Name (ARN) of the access budget resource to filter privacy
                budgets by.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/memberships/{membershipIdentifier}/privacybudgets"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            query_params=[
                param[PrivacyBudgetTypeOrStr]("privacyBudgetType", privacy_budget_type),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("accessBudgetResourceArn", access_budget_resource_arn),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPrivacyBudgetsOutput],
            error_mapper=list_privacy_budgets_error_mapper,
            request_options=request_options,
        )

    def list_schemas(
        self,
        collaboration_identifier: str,
        *,
        schema_type: SchemaTypeOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSchemasOutput, ListSchemasErrorBody]:
        """Lists the schemas for relations within a collaboration.

        Args:
            collaboration_identifier: A unique identifier for the collaboration that the schema belongs to. Currently
                accepts a collaboration ID.
            schema_type: If present, filter schemas by schema type.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a ``nextToken`` even if the ``maxResults``
                value has not been met.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/collaborations/{collaborationIdentifier}/schemas"),
            path_params=[param[str]("collaborationIdentifier", collaboration_identifier)],
            query_params=[
                param[SchemaTypeOrStr | None]("schemaType", schema_type),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListSchemasOutput],
            error_mapper=list_schemas_error_mapper,
            request_options=request_options,
        )

    def populate_id_mapping_table(
        self,
        id_mapping_table_identifier: str,
        membership_identifier: str,
        *,
        body: MembershipsIdmappingtablesPopulateRequest | MembershipsIdmappingtablesPopulateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PopulateIdMappingTableOutput, PopulateIdMappingTableErrorBody]:
        """Defines the information that's necessary to populate an ID mapping table.

        Args:
            id_mapping_table_identifier: The unique identifier of the ID mapping table that you want to populate.
            membership_identifier: The unique identifier of the membership that contains the ID mapping table that you
                want to populate.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/idmappingtables/{idMappingTableIdentifier}/populate"
            ),
            path_params=[
                param[str]("idMappingTableIdentifier", id_mapping_table_identifier),
                param[str]("membershipIdentifier", membership_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                MembershipsIdmappingtablesPopulateRequest | MembershipsIdmappingtablesPopulateRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PopulateIdMappingTableOutput],
            error_mapper=populate_id_mapping_table_error_mapper,
            request_options=request_options,
        )

    def populate_intermediate_table(
        self,
        intermediate_table_identifier: str,
        membership_identifier: str,
        *,
        body: (
            MembershipsIntermediateTablesPopulateRequest | MembershipsIntermediateTablesPopulateRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PopulateIntermediateTableOutput, PopulateIntermediateTableErrorBody]:
        """Runs the stored query of an intermediate table and makes the results available for querying. Each call
        creates a new version. Use GetProtectedQuery with the returned analysis ID to track progress. Only the
        intermediate table owner can call this operation.

        Args:
            intermediate_table_identifier: The unique identifier of the intermediate table to populate.
            membership_identifier: The unique identifier of the membership that contains the intermediate table.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/intermediateTables/{intermediateTableIdentifier}/populate"
            ),
            path_params=[
                param[str]("intermediateTableIdentifier", intermediate_table_identifier),
                param[str]("membershipIdentifier", membership_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                MembershipsIntermediateTablesPopulateRequest | MembershipsIntermediateTablesPopulateRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PopulateIntermediateTableOutput],
            error_mapper=populate_intermediate_table_error_mapper,
            request_options=request_options,
        )

    def preview_privacy_impact(
        self,
        membership_identifier: str,
        *,
        body: MembershipsPreviewprivacyimpactRequest | MembershipsPreviewprivacyimpactRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PreviewPrivacyImpactOutput, PreviewPrivacyImpactErrorBody]:
        """An estimate of the number of aggregation functions that the member who can query can run given epsilon and
        noise parameters.

        Args:
            membership_identifier: A unique identifier for one of your memberships for a collaboration. Accepts a
                membership ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memberships/{membershipIdentifier}/previewprivacyimpact"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MembershipsPreviewprivacyimpactRequest | MembershipsPreviewprivacyimpactRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PreviewPrivacyImpactOutput],
            error_mapper=preview_privacy_impact_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_get_collaboration_analysis_template(
        self,
        collaboration_identifier: str,
        *,
        body: (
            CollaborationsBatchAnalysistemplatesRequest | CollaborationsBatchAnalysistemplatesRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetCollaborationAnalysisTemplateOutput, BatchGetCollaborationAnalysisTemplateErrorBody]:
        """Retrieves multiple analysis templates within a collaboration by their Amazon Resource Names (ARNs).

        Args:
            collaboration_identifier: A unique identifier for the collaboration that the analysis templates belong to.
                Currently accepts collaboration ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/collaborations/{collaborationIdentifier}/batch-analysistemplates"),
            path_params=[param[str]("collaborationIdentifier", collaboration_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                CollaborationsBatchAnalysistemplatesRequest | CollaborationsBatchAnalysistemplatesRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchGetCollaborationAnalysisTemplateOutput],
            error_mapper=batch_get_collaboration_analysis_template_error_mapper,
            request_options=request_options,
        )

    async def batch_get_schema(
        self,
        collaboration_identifier: str,
        *,
        body: CollaborationsBatchSchemaRequest | CollaborationsBatchSchemaRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetSchemaOutput, BatchGetSchemaErrorBody]:
        """Retrieves multiple schemas by their identifiers.

        Args:
            collaboration_identifier: A unique identifier for the collaboration that the schemas belong to. Currently
                accepts collaboration ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/collaborations/{collaborationIdentifier}/batch-schema"),
            path_params=[param[str]("collaborationIdentifier", collaboration_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CollaborationsBatchSchemaRequest | CollaborationsBatchSchemaRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchGetSchemaOutput],
            error_mapper=batch_get_schema_error_mapper,
            request_options=request_options,
        )

    async def batch_get_schema_analysis_rule(
        self,
        collaboration_identifier: str,
        *,
        body: (
            CollaborationsBatchSchemaAnalysisRuleRequest | CollaborationsBatchSchemaAnalysisRuleRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetSchemaAnalysisRuleOutput, BatchGetSchemaAnalysisRuleErrorBody]:
        """Retrieves multiple analysis rule schemas.

        Args:
            collaboration_identifier: The unique identifier of the collaboration that contains the schema analysis rule.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/collaborations/{collaborationIdentifier}/batch-schema-analysis-rule"),
            path_params=[param[str]("collaborationIdentifier", collaboration_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                CollaborationsBatchSchemaAnalysisRuleRequest | CollaborationsBatchSchemaAnalysisRuleRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchGetSchemaAnalysisRuleOutput],
            error_mapper=batch_get_schema_analysis_rule_error_mapper,
            request_options=request_options,
        )

    async def delete_member(
        self,
        collaboration_identifier: str,
        account_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteMemberErrorBody]:
        """Removes the specified member from a collaboration. The removed member is placed in the Removed status and
        can't interact with the collaboration. The removed member's data is inaccessible to active members of the
        collaboration.

        Args:
            collaboration_identifier: The unique identifier for the associated collaboration.
            account_id: The account ID of the member to remove.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/collaborations/{collaborationIdentifier}/member/{accountId}"),
            path_params=[
                param[str]("collaborationIdentifier", collaboration_identifier),
                param[str]("accountId", account_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_member_error_mapper,
            request_options=request_options,
        )

    async def disallow_intermediate_table(
        self,
        membership_identifier: str,
        *,
        body: (
            MembershipsDisallowIntermediateTableRequest | MembershipsDisallowIntermediateTableRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisallowIntermediateTableErrorBody]:
        """Marks an intermediate table as invalid when it references the caller's base table. The data provider (base
        table owner) calls this operation, not the intermediate table owner. By default, the operation also marks all
        descendant intermediate tables as invalid.

        Args:
            membership_identifier: The unique identifier of the membership that contains the intermediate table to
                disallow.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memberships/{membershipIdentifier}/disallowIntermediateTable"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                MembershipsDisallowIntermediateTableRequest | MembershipsDisallowIntermediateTableRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disallow_intermediate_table_error_mapper,
            request_options=request_options,
        )

    async def get_schema(
        self, collaboration_identifier: str, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetSchemaOutput, GetSchemaErrorBody]:
        """Retrieves the schema for a relation within a collaboration.

        Args:
            collaboration_identifier: A unique identifier for the collaboration that the schema belongs to. Currently
                accepts a collaboration ID.
            name: The name of the relation to retrieve the schema for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/collaborations/{collaborationIdentifier}/schemas/{name}"),
            path_params=[param[str]("collaborationIdentifier", collaboration_identifier), param[str]("name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSchemaOutput],
            error_mapper=get_schema_error_mapper,
            request_options=request_options,
        )

    async def list_collaboration_privacy_budgets(
        self,
        collaboration_identifier: str,
        privacy_budget_type: PrivacyBudgetTypeOrStr,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        access_budget_resource_arn: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCollaborationPrivacyBudgetsOutput, ListCollaborationPrivacyBudgetsErrorBody]:
        """Returns an array that summarizes each privacy budget in a specified collaboration. The summary includes the
        collaboration ARN, creation time, creating account, and privacy budget details.

        Args:
            collaboration_identifier: A unique identifier for one of your collaborations.
            privacy_budget_type: Specifies the type of the privacy budget.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a ``nextToken`` even if the ``maxResults``
                value has not been met.
            next_token: The pagination token that's used to fetch the next set of results.
            access_budget_resource_arn: The Amazon Resource Name (ARN) of the Configured Table Association
                (ConfiguredTableAssociation) used to filter privacy budgets.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/collaborations/{collaborationIdentifier}/privacybudgets"),
            path_params=[param[str]("collaborationIdentifier", collaboration_identifier)],
            query_params=[
                param[PrivacyBudgetTypeOrStr]("privacyBudgetType", privacy_budget_type),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("accessBudgetResourceArn", access_budget_resource_arn),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCollaborationPrivacyBudgetsOutput],
            error_mapper=list_collaboration_privacy_budgets_error_mapper,
            request_options=request_options,
        )

    async def list_intermediate_table_versions(
        self,
        membership_identifier: str,
        intermediate_table_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIntermediateTableVersionsOutput, ListIntermediateTableVersionsErrorBody]:
        """Lists the version history of an intermediate table. Each call to PopulateIntermediateTable creates a new
        version. We recommend using pagination to ensure that the operation returns quickly and successfully.

        Args:
            membership_identifier: The unique identifier of the membership that contains the intermediate table.
            intermediate_table_identifier: The unique identifier of the intermediate table for which to list versions.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a nextToken even if the maxResults value
                has not been met.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/intermediateTables/{intermediateTableIdentifier}/versions"
            ),
            path_params=[
                param[str]("membershipIdentifier", membership_identifier),
                param[str]("intermediateTableIdentifier", intermediate_table_identifier),
            ],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListIntermediateTableVersionsOutput],
            error_mapper=list_intermediate_table_versions_error_mapper,
            request_options=request_options,
        )

    async def list_members(
        self,
        collaboration_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMembersOutput, ListMembersErrorBody]:
        """Lists all members within a collaboration.

        Args:
            collaboration_identifier: The identifier of the collaboration in which the members are listed.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a ``nextToken`` even if the ``maxResults``
                value has not been met.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/collaborations/{collaborationIdentifier}/members"),
            path_params=[param[str]("collaborationIdentifier", collaboration_identifier)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListMembersOutput],
            error_mapper=list_members_error_mapper,
            request_options=request_options,
        )

    async def list_privacy_budgets(
        self,
        membership_identifier: str,
        privacy_budget_type: PrivacyBudgetTypeOrStr,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        access_budget_resource_arn: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPrivacyBudgetsOutput, ListPrivacyBudgetsErrorBody]:
        """Returns detailed information about the privacy budgets in a specified membership.

        Args:
            membership_identifier: A unique identifier for one of your memberships for a collaboration. The privacy
                budget is retrieved from the collaboration that this membership belongs to. Accepts a membership ID.
            privacy_budget_type: The privacy budget type.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a ``nextToken`` even if the ``maxResults``
                value has not been met.
            access_budget_resource_arn: The Amazon Resource Name (ARN) of the access budget resource to filter privacy
                budgets by.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/memberships/{membershipIdentifier}/privacybudgets"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            query_params=[
                param[PrivacyBudgetTypeOrStr]("privacyBudgetType", privacy_budget_type),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("accessBudgetResourceArn", access_budget_resource_arn),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPrivacyBudgetsOutput],
            error_mapper=list_privacy_budgets_error_mapper,
            request_options=request_options,
        )

    async def list_schemas(
        self,
        collaboration_identifier: str,
        *,
        schema_type: SchemaTypeOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSchemasOutput, ListSchemasErrorBody]:
        """Lists the schemas for relations within a collaboration.

        Args:
            collaboration_identifier: A unique identifier for the collaboration that the schema belongs to. Currently
                accepts a collaboration ID.
            schema_type: If present, filter schemas by schema type.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results that are returned for an API request call. The service chooses a
                default number if you don't set one. The service might return a ``nextToken`` even if the ``maxResults``
                value has not been met.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/collaborations/{collaborationIdentifier}/schemas"),
            path_params=[param[str]("collaborationIdentifier", collaboration_identifier)],
            query_params=[
                param[SchemaTypeOrStr | None]("schemaType", schema_type),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListSchemasOutput],
            error_mapper=list_schemas_error_mapper,
            request_options=request_options,
        )

    async def populate_id_mapping_table(
        self,
        id_mapping_table_identifier: str,
        membership_identifier: str,
        *,
        body: MembershipsIdmappingtablesPopulateRequest | MembershipsIdmappingtablesPopulateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PopulateIdMappingTableOutput, PopulateIdMappingTableErrorBody]:
        """Defines the information that's necessary to populate an ID mapping table.

        Args:
            id_mapping_table_identifier: The unique identifier of the ID mapping table that you want to populate.
            membership_identifier: The unique identifier of the membership that contains the ID mapping table that you
                want to populate.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/idmappingtables/{idMappingTableIdentifier}/populate"
            ),
            path_params=[
                param[str]("idMappingTableIdentifier", id_mapping_table_identifier),
                param[str]("membershipIdentifier", membership_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                MembershipsIdmappingtablesPopulateRequest | MembershipsIdmappingtablesPopulateRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PopulateIdMappingTableOutput],
            error_mapper=populate_id_mapping_table_error_mapper,
            request_options=request_options,
        )

    async def populate_intermediate_table(
        self,
        intermediate_table_identifier: str,
        membership_identifier: str,
        *,
        body: (
            MembershipsIntermediateTablesPopulateRequest | MembershipsIntermediateTablesPopulateRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PopulateIntermediateTableOutput, PopulateIntermediateTableErrorBody]:
        """Runs the stored query of an intermediate table and makes the results available for querying. Each call
        creates a new version. Use GetProtectedQuery with the returned analysis ID to track progress. Only the
        intermediate table owner can call this operation.

        Args:
            intermediate_table_identifier: The unique identifier of the intermediate table to populate.
            membership_identifier: The unique identifier of the membership that contains the intermediate table.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/memberships/{membershipIdentifier}/intermediateTables/{intermediateTableIdentifier}/populate"
            ),
            path_params=[
                param[str]("intermediateTableIdentifier", intermediate_table_identifier),
                param[str]("membershipIdentifier", membership_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                MembershipsIntermediateTablesPopulateRequest | MembershipsIntermediateTablesPopulateRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PopulateIntermediateTableOutput],
            error_mapper=populate_intermediate_table_error_mapper,
            request_options=request_options,
        )

    async def preview_privacy_impact(
        self,
        membership_identifier: str,
        *,
        body: MembershipsPreviewprivacyimpactRequest | MembershipsPreviewprivacyimpactRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PreviewPrivacyImpactOutput, PreviewPrivacyImpactErrorBody]:
        """An estimate of the number of aggregation functions that the member who can query can run given epsilon and
        noise parameters.

        Args:
            membership_identifier: A unique identifier for one of your memberships for a collaboration. Accepts a
                membership ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memberships/{membershipIdentifier}/previewprivacyimpact"),
            path_params=[param[str]("membershipIdentifier", membership_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MembershipsPreviewprivacyimpactRequest | MembershipsPreviewprivacyimpactRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PreviewPrivacyImpactOutput],
            error_mapper=preview_privacy_impact_error_mapper,
            request_options=request_options,
        )
