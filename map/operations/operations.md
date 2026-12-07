<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_clean_rooms/apis/operations.py` · 14 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.batch_get_collaboration_analysis_template

- **Route**: `POST /collaborations/{collaborationIdentifier}/batch-analysistemplates`
- **Auth**: `sigv4`
- **Signature**: `def batch_get_collaboration_analysis_template(collaboration_identifier: str, *, body: CollaborationsBatchAnalysistemplatesRequest | CollaborationsBatchAnalysistemplatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `collaboration_identifier`
- **Params**: `collaboration_identifier` — path `collaborationIdentifier` · `body` — JSON body
- **Returns (parsed)**: `BatchGetCollaborationAnalysisTemplateOutput`
- **Returns (raw)**: `ApiResult[BatchGetCollaborationAnalysisTemplateOutput, BatchGetCollaborationAnalysisTemplateErrorBody]`
- **Error**: `BatchGetCollaborationAnalysisTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CollaborationsBatchAnalysistemplatesRequest` | `amazon_clean_rooms/models/collaborations_batch_analysistemplates_request.py` |
| `CollaborationsBatchAnalysistemplatesRequestDict` | `amazon_clean_rooms/models/collaborations_batch_analysistemplates_request.py` |
| `BatchGetCollaborationAnalysisTemplateOutput` | `amazon_clean_rooms/models/batch_get_collaboration_analysis_template_output.py` |
| `BatchGetCollaborationAnalysisTemplateErrorBody` | `amazon_clean_rooms/errors/batch_get_collaboration_analysis_template_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.operations.batch_get_schema

- **Route**: `POST /collaborations/{collaborationIdentifier}/batch-schema`
- **Auth**: `sigv4`
- **Signature**: `def batch_get_schema(collaboration_identifier: str, *, body: CollaborationsBatchSchemaRequest | CollaborationsBatchSchemaRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `collaboration_identifier`
- **Params**: `collaboration_identifier` — path `collaborationIdentifier` · `body` — JSON body
- **Returns (parsed)**: `BatchGetSchemaOutput`
- **Returns (raw)**: `ApiResult[BatchGetSchemaOutput, BatchGetSchemaErrorBody]`
- **Error**: `BatchGetSchemaErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CollaborationsBatchSchemaRequest` | `amazon_clean_rooms/models/collaborations_batch_schema_request.py` |
| `CollaborationsBatchSchemaRequestDict` | `amazon_clean_rooms/models/collaborations_batch_schema_request.py` |
| `BatchGetSchemaOutput` | `amazon_clean_rooms/models/batch_get_schema_output.py` |
| `BatchGetSchemaErrorBody` | `amazon_clean_rooms/errors/batch_get_schema_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.operations.batch_get_schema_analysis_rule

- **Route**: `POST /collaborations/{collaborationIdentifier}/batch-schema-analysis-rule`
- **Auth**: `sigv4`
- **Signature**: `def batch_get_schema_analysis_rule(collaboration_identifier: str, *, body: CollaborationsBatchSchemaAnalysisRuleRequest | CollaborationsBatchSchemaAnalysisRuleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `collaboration_identifier`
- **Params**: `collaboration_identifier` — path `collaborationIdentifier` · `body` — JSON body
- **Returns (parsed)**: `BatchGetSchemaAnalysisRuleOutput`
- **Returns (raw)**: `ApiResult[BatchGetSchemaAnalysisRuleOutput, BatchGetSchemaAnalysisRuleErrorBody]`
- **Error**: `BatchGetSchemaAnalysisRuleErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CollaborationsBatchSchemaAnalysisRuleRequest` | `amazon_clean_rooms/models/collaborations_batch_schema_analysis_rule_request.py` |
| `CollaborationsBatchSchemaAnalysisRuleRequestDict` | `amazon_clean_rooms/models/collaborations_batch_schema_analysis_rule_request.py` |
| `BatchGetSchemaAnalysisRuleOutput` | `amazon_clean_rooms/models/batch_get_schema_analysis_rule_output.py` |
| `BatchGetSchemaAnalysisRuleErrorBody` | `amazon_clean_rooms/errors/batch_get_schema_analysis_rule_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.operations.delete_member

- **Route**: `DELETE /collaborations/{collaborationIdentifier}/member/{accountId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_member(collaboration_identifier: str, account_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `collaboration_identifier`, `account_id`
- **Params**: `collaboration_identifier` — path `collaborationIdentifier` · `account_id` — path `accountId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteMemberErrorBody]`
- **Error**: `DeleteMemberErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteMemberErrorBody` | `amazon_clean_rooms/errors/delete_member_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_clean_rooms/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.operations.disallow_intermediate_table

- **Route**: `POST /memberships/{membershipIdentifier}/disallowIntermediateTable`
- **Auth**: `sigv4`
- **Signature**: `def disallow_intermediate_table(membership_identifier: str, *, body: MembershipsDisallowIntermediateTableRequest | MembershipsDisallowIntermediateTableRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DisallowIntermediateTableErrorBody]`
- **Error**: `DisallowIntermediateTableErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MembershipsDisallowIntermediateTableRequest` | `amazon_clean_rooms/models/memberships_disallow_intermediate_table_request.py` |
| `MembershipsDisallowIntermediateTableRequestDict` | `amazon_clean_rooms/models/memberships_disallow_intermediate_table_request.py` |
| `DisallowIntermediateTableErrorBody` | `amazon_clean_rooms/errors/disallow_intermediate_table_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_clean_rooms/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.operations.get_schema

- **Route**: `GET /collaborations/{collaborationIdentifier}/schemas/{name}`
- **Auth**: `sigv4`
- **Signature**: `def get_schema(collaboration_identifier: str, name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `collaboration_identifier`, `name`
- **Params**: `collaboration_identifier` — path `collaborationIdentifier` · `name` — path
- **Returns (parsed)**: `GetSchemaOutput`
- **Returns (raw)**: `ApiResult[GetSchemaOutput, GetSchemaErrorBody]`
- **Error**: `GetSchemaErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSchemaOutput` | `amazon_clean_rooms/models/get_schema_output.py` |
| `GetSchemaErrorBody` | `amazon_clean_rooms/errors/get_schema_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.operations.list_collaboration_privacy_budgets

- **Route**: `GET /collaborations/{collaborationIdentifier}/privacybudgets`
- **Auth**: `sigv4`
- **Signature**: `def list_collaboration_privacy_budgets(collaboration_identifier: str, privacy_budget_type: PrivacyBudgetTypeOrStr, *, max_results: int | None = None, next_token: str | None = None, access_budget_resource_arn: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `collaboration_identifier`, `privacy_budget_type`
- **Params**: `collaboration_identifier` — path `collaborationIdentifier` · `privacy_budget_type` — query `privacyBudgetType` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `access_budget_resource_arn` — query `accessBudgetResourceArn`
- **Returns (parsed)**: `ListCollaborationPrivacyBudgetsOutput`
- **Returns (raw)**: `ApiResult[ListCollaborationPrivacyBudgetsOutput, ListCollaborationPrivacyBudgetsErrorBody]`
- **Error**: `ListCollaborationPrivacyBudgetsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PrivacyBudgetTypeOrStr` | `amazon_clean_rooms/models/enums/privacy_budget_type.py` |
| `ListCollaborationPrivacyBudgetsOutput` | `amazon_clean_rooms/models/list_collaboration_privacy_budgets_output.py` |
| `ListCollaborationPrivacyBudgetsErrorBody` | `amazon_clean_rooms/errors/list_collaboration_privacy_budgets_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.operations.list_intermediate_table_versions

- **Route**: `GET /memberships/{membershipIdentifier}/intermediateTables/{intermediateTableIdentifier}/versions`
- **Auth**: `sigv4`
- **Signature**: `def list_intermediate_table_versions(membership_identifier: str, intermediate_table_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`, `intermediate_table_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `intermediate_table_identifier` — path `intermediateTableIdentifier` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListIntermediateTableVersionsOutput`
- **Returns (raw)**: `ApiResult[ListIntermediateTableVersionsOutput, ListIntermediateTableVersionsErrorBody]`
- **Error**: `ListIntermediateTableVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListIntermediateTableVersionsOutput` | `amazon_clean_rooms/models/list_intermediate_table_versions_output.py` |
| `ListIntermediateTableVersionsErrorBody` | `amazon_clean_rooms/errors/list_intermediate_table_versions_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.operations.list_members

- **Route**: `GET /collaborations/{collaborationIdentifier}/members`
- **Auth**: `sigv4`
- **Signature**: `def list_members(collaboration_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `collaboration_identifier`
- **Params**: `collaboration_identifier` — path `collaborationIdentifier` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListMembersOutput`
- **Returns (raw)**: `ApiResult[ListMembersOutput, ListMembersErrorBody]`
- **Error**: `ListMembersErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListMembersOutput` | `amazon_clean_rooms/models/list_members_output.py` |
| `ListMembersErrorBody` | `amazon_clean_rooms/errors/list_members_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.operations.list_privacy_budgets

- **Route**: `GET /memberships/{membershipIdentifier}/privacybudgets`
- **Auth**: `sigv4`
- **Signature**: `def list_privacy_budgets(membership_identifier: str, privacy_budget_type: PrivacyBudgetTypeOrStr, *, next_token: str | None = None, max_results: int | None = None, access_budget_resource_arn: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`, `privacy_budget_type`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `privacy_budget_type` — query `privacyBudgetType` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `access_budget_resource_arn` — query `accessBudgetResourceArn`
- **Returns (parsed)**: `ListPrivacyBudgetsOutput`
- **Returns (raw)**: `ApiResult[ListPrivacyBudgetsOutput, ListPrivacyBudgetsErrorBody]`
- **Error**: `ListPrivacyBudgetsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PrivacyBudgetTypeOrStr` | `amazon_clean_rooms/models/enums/privacy_budget_type.py` |
| `ListPrivacyBudgetsOutput` | `amazon_clean_rooms/models/list_privacy_budgets_output.py` |
| `ListPrivacyBudgetsErrorBody` | `amazon_clean_rooms/errors/list_privacy_budgets_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.operations.list_schemas

- **Route**: `GET /collaborations/{collaborationIdentifier}/schemas`
- **Auth**: `sigv4`
- **Signature**: `def list_schemas(collaboration_identifier: str, *, schema_type: SchemaTypeOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `collaboration_identifier`
- **Params**: `collaboration_identifier` — path `collaborationIdentifier` · `schema_type` — query `schemaType` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListSchemasOutput`
- **Returns (raw)**: `ApiResult[ListSchemasOutput, ListSchemasErrorBody]`
- **Error**: `ListSchemasErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SchemaTypeOrStr` | `amazon_clean_rooms/models/enums/schema_type.py` |
| `ListSchemasOutput` | `amazon_clean_rooms/models/list_schemas_output.py` |
| `ListSchemasErrorBody` | `amazon_clean_rooms/errors/list_schemas_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.operations.populate_id_mapping_table

- **Route**: `POST /memberships/{membershipIdentifier}/idmappingtables/{idMappingTableIdentifier}/populate`
- **Auth**: `sigv4`
- **Signature**: `def populate_id_mapping_table(id_mapping_table_identifier: str, membership_identifier: str, *, body: MembershipsIdmappingtablesPopulateRequest | MembershipsIdmappingtablesPopulateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_mapping_table_identifier`, `membership_identifier`
- **Params**: `id_mapping_table_identifier` — path `idMappingTableIdentifier` · `membership_identifier` — path `membershipIdentifier` · `body` — JSON body
- **Returns (parsed)**: `PopulateIdMappingTableOutput`
- **Returns (raw)**: `ApiResult[PopulateIdMappingTableOutput, PopulateIdMappingTableErrorBody]`
- **Error**: `PopulateIdMappingTableErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MembershipsIdmappingtablesPopulateRequest` | `amazon_clean_rooms/models/memberships_idmappingtables_populate_request.py` |
| `MembershipsIdmappingtablesPopulateRequestDict` | `amazon_clean_rooms/models/memberships_idmappingtables_populate_request.py` |
| `PopulateIdMappingTableOutput` | `amazon_clean_rooms/models/populate_id_mapping_table_output.py` |
| `PopulateIdMappingTableErrorBody` | `amazon_clean_rooms/errors/populate_id_mapping_table_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_clean_rooms/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_clean_rooms/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.operations.populate_intermediate_table

- **Route**: `POST /memberships/{membershipIdentifier}/intermediateTables/{intermediateTableIdentifier}/populate`
- **Auth**: `sigv4`
- **Signature**: `def populate_intermediate_table(intermediate_table_identifier: str, membership_identifier: str, *, body: MembershipsIntermediateTablesPopulateRequest | MembershipsIntermediateTablesPopulateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `intermediate_table_identifier`, `membership_identifier`
- **Params**: `intermediate_table_identifier` — path `intermediateTableIdentifier` · `membership_identifier` — path `membershipIdentifier` · `body` — JSON body
- **Returns (parsed)**: `PopulateIntermediateTableOutput`
- **Returns (raw)**: `ApiResult[PopulateIntermediateTableOutput, PopulateIntermediateTableErrorBody]`
- **Error**: `PopulateIntermediateTableErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MembershipsIntermediateTablesPopulateRequest` | `amazon_clean_rooms/models/memberships_intermediate_tables_populate_request.py` |
| `MembershipsIntermediateTablesPopulateRequestDict` | `amazon_clean_rooms/models/memberships_intermediate_tables_populate_request.py` |
| `PopulateIntermediateTableOutput` | `amazon_clean_rooms/models/populate_intermediate_table_output.py` |
| `PopulateIntermediateTableErrorBody` | `amazon_clean_rooms/errors/populate_intermediate_table_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_clean_rooms/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_clean_rooms/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.operations.preview_privacy_impact

- **Route**: `POST /memberships/{membershipIdentifier}/previewprivacyimpact`
- **Auth**: `sigv4`
- **Signature**: `def preview_privacy_impact(membership_identifier: str, *, body: MembershipsPreviewprivacyimpactRequest | MembershipsPreviewprivacyimpactRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `body` — JSON body
- **Returns (parsed)**: `PreviewPrivacyImpactOutput`
- **Returns (raw)**: `ApiResult[PreviewPrivacyImpactOutput, PreviewPrivacyImpactErrorBody]`
- **Error**: `PreviewPrivacyImpactErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MembershipsPreviewprivacyimpactRequest` | `amazon_clean_rooms/models/memberships_previewprivacyimpact_request.py` |
| `MembershipsPreviewprivacyimpactRequestDict` | `amazon_clean_rooms/models/memberships_previewprivacyimpact_request.py` |
| `PreviewPrivacyImpactOutput` | `amazon_clean_rooms/models/preview_privacy_impact_output.py` |
| `PreviewPrivacyImpactErrorBody` | `amazon_clean_rooms/errors/preview_privacy_impact_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

