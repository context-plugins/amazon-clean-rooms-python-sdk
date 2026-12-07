<!-- Generated file — do not edit; regenerated with the SDK. -->

# AnalysisruleApi — operations

Accessor: `client.analysisrule_api` · Source: `amazon_clean_rooms/apis/analysisrule_api.py` · 13 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.analysisrule_api.create_configured_table_analysis_rule

- **Route**: `POST /configuredTables/{configuredTableIdentifier}/analysisRule`
- **Auth**: `sigv4`
- **Signature**: `def create_configured_table_analysis_rule(configured_table_identifier: str, *, body: ConfiguredTablesAnalysisRuleRequest | ConfiguredTablesAnalysisRuleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `configured_table_identifier`
- **Params**: `configured_table_identifier` — path `configuredTableIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateConfiguredTableAnalysisRuleOutput`
- **Returns (raw)**: `ApiResult[CreateConfiguredTableAnalysisRuleOutput, CreateConfiguredTableAnalysisRuleErrorBody]`
- **Error**: `CreateConfiguredTableAnalysisRuleErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ConfiguredTablesAnalysisRuleRequest` | `amazon_clean_rooms/models/configured_tables_analysis_rule_request.py` |
| `ConfiguredTablesAnalysisRuleRequestDict` | `amazon_clean_rooms/models/configured_tables_analysis_rule_request.py` |
| `CreateConfiguredTableAnalysisRuleOutput` | `amazon_clean_rooms/models/create_configured_table_analysis_rule_output.py` |
| `CreateConfiguredTableAnalysisRuleErrorBody` | `amazon_clean_rooms/errors/create_configured_table_analysis_rule_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_clean_rooms/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_clean_rooms/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.analysisrule_api.create_configured_table_association_analysis_rule

- **Route**: `POST /memberships/{membershipIdentifier}/configuredTableAssociations/{configuredTableAssociationIdentifier}/analysisRule`
- **Auth**: `sigv4`
- **Signature**: `def create_configured_table_association_analysis_rule(membership_identifier: str, configured_table_association_identifier: str, *, body: MembershipsConfiguredTableAssociationsAnalysisRuleRequest | MembershipsConfiguredTableAssociationsAnalysisRuleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`, `configured_table_association_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `configured_table_association_identifier` — path `configuredTableAssociationIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateConfiguredTableAssociationAnalysisRuleOutput`
- **Returns (raw)**: `ApiResult[CreateConfiguredTableAssociationAnalysisRuleOutput, CreateConfiguredTableAssociationAnalysisRuleErrorBody]`
- **Error**: `CreateConfiguredTableAssociationAnalysisRuleErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MembershipsConfiguredTableAssociationsAnalysisRuleRequest` | `amazon_clean_rooms/models/memberships_configured_table_associations_analysis_rule_request.py` |
| `MembershipsConfiguredTableAssociationsAnalysisRuleRequestDict` | `amazon_clean_rooms/models/memberships_configured_table_associations_analysis_rule_request.py` |
| `CreateConfiguredTableAssociationAnalysisRuleOutput` | `amazon_clean_rooms/models/create_configured_table_association_analysis_rule_output.py` |
| `CreateConfiguredTableAssociationAnalysisRuleErrorBody` | `amazon_clean_rooms/errors/create_configured_table_association_analysis_rule_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_clean_rooms/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.analysisrule_api.create_intermediate_table_analysis_rule

- **Route**: `POST /memberships/{membershipIdentifier}/intermediateTables/{intermediateTableIdentifier}/analysisRule`
- **Auth**: `sigv4`
- **Signature**: `def create_intermediate_table_analysis_rule(membership_identifier: str, intermediate_table_identifier: str, *, body: MembershipsIntermediateTablesAnalysisRuleRequest | MembershipsIntermediateTablesAnalysisRuleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`, `intermediate_table_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `intermediate_table_identifier` — path `intermediateTableIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateIntermediateTableAnalysisRuleOutput`
- **Returns (raw)**: `ApiResult[CreateIntermediateTableAnalysisRuleOutput, CreateIntermediateTableAnalysisRuleErrorBody]`
- **Error**: `CreateIntermediateTableAnalysisRuleErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MembershipsIntermediateTablesAnalysisRuleRequest` | `amazon_clean_rooms/models/memberships_intermediate_tables_analysis_rule_request.py` |
| `MembershipsIntermediateTablesAnalysisRuleRequestDict` | `amazon_clean_rooms/models/memberships_intermediate_tables_analysis_rule_request.py` |
| `CreateIntermediateTableAnalysisRuleOutput` | `amazon_clean_rooms/models/create_intermediate_table_analysis_rule_output.py` |
| `CreateIntermediateTableAnalysisRuleErrorBody` | `amazon_clean_rooms/errors/create_intermediate_table_analysis_rule_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_clean_rooms/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_clean_rooms/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.analysisrule_api.delete_configured_table_analysis_rule

- **Route**: `DELETE /configuredTables/{configuredTableIdentifier}/analysisRule/{analysisRuleType}`
- **Auth**: `sigv4`
- **Signature**: `def delete_configured_table_analysis_rule(configured_table_identifier: str, analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `configured_table_identifier`, `analysis_rule_type`
- **Params**: `configured_table_identifier` — path `configuredTableIdentifier` · `analysis_rule_type` — path `analysisRuleType`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteConfiguredTableAnalysisRuleErrorBody]`
- **Error**: `DeleteConfiguredTableAnalysisRuleErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AnalysisRuleTypeVariantUrhsjbOrStr` | `amazon_clean_rooms/models/enums/analysis_rule_type_variant_urhsjb.py` |
| `DeleteConfiguredTableAnalysisRuleErrorBody` | `amazon_clean_rooms/errors/delete_configured_table_analysis_rule_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_clean_rooms/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.analysisrule_api.delete_configured_table_association_analysis_rule

- **Route**: `DELETE /memberships/{membershipIdentifier}/configuredTableAssociations/{configuredTableAssociationIdentifier}/analysisRule/{analysisRuleType}`
- **Auth**: `sigv4`
- **Signature**: `def delete_configured_table_association_analysis_rule(membership_identifier: str, configured_table_association_identifier: str, analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`, `configured_table_association_identifier`, `analysis_rule_type`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `configured_table_association_identifier` — path `configuredTableAssociationIdentifier` · `analysis_rule_type` — path `analysisRuleType`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteConfiguredTableAssociationAnalysisRuleErrorBody]`
- **Error**: `DeleteConfiguredTableAssociationAnalysisRuleErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AnalysisRuleTypeVariantUrhsjbOrStr` | `amazon_clean_rooms/models/enums/analysis_rule_type_variant_urhsjb.py` |
| `DeleteConfiguredTableAssociationAnalysisRuleErrorBody` | `amazon_clean_rooms/errors/delete_configured_table_association_analysis_rule_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_clean_rooms/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.analysisrule_api.delete_intermediate_table_analysis_rule

- **Route**: `DELETE /memberships/{membershipIdentifier}/intermediateTables/{intermediateTableIdentifier}/analysisRule/{analysisRuleType}`
- **Auth**: `sigv4`
- **Signature**: `def delete_intermediate_table_analysis_rule(membership_identifier: str, intermediate_table_identifier: str, analysis_rule_type: AnalysisRuleTypeWithoutAggregationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`, `intermediate_table_identifier`, `analysis_rule_type`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `intermediate_table_identifier` — path `intermediateTableIdentifier` · `analysis_rule_type` — path `analysisRuleType`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteIntermediateTableAnalysisRuleErrorBody]`
- **Error**: `DeleteIntermediateTableAnalysisRuleErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AnalysisRuleTypeWithoutAggregationOrStr` | `amazon_clean_rooms/models/enums/analysis_rule_type_without_aggregation.py` |
| `DeleteIntermediateTableAnalysisRuleErrorBody` | `amazon_clean_rooms/errors/delete_intermediate_table_analysis_rule_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_clean_rooms/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.analysisrule_api.get_configured_table_analysis_rule

- **Route**: `GET /configuredTables/{configuredTableIdentifier}/analysisRule/{analysisRuleType}`
- **Auth**: `sigv4`
- **Signature**: `def get_configured_table_analysis_rule(configured_table_identifier: str, analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `configured_table_identifier`, `analysis_rule_type`
- **Params**: `configured_table_identifier` — path `configuredTableIdentifier` · `analysis_rule_type` — path `analysisRuleType`
- **Returns (parsed)**: `GetConfiguredTableAnalysisRuleOutput`
- **Returns (raw)**: `ApiResult[GetConfiguredTableAnalysisRuleOutput, GetConfiguredTableAnalysisRuleErrorBody]`
- **Error**: `GetConfiguredTableAnalysisRuleErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AnalysisRuleTypeVariantUrhsjbOrStr` | `amazon_clean_rooms/models/enums/analysis_rule_type_variant_urhsjb.py` |
| `GetConfiguredTableAnalysisRuleOutput` | `amazon_clean_rooms/models/get_configured_table_analysis_rule_output.py` |
| `GetConfiguredTableAnalysisRuleErrorBody` | `amazon_clean_rooms/errors/get_configured_table_analysis_rule_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.analysisrule_api.get_configured_table_association_analysis_rule

- **Route**: `GET /memberships/{membershipIdentifier}/configuredTableAssociations/{configuredTableAssociationIdentifier}/analysisRule/{analysisRuleType}`
- **Auth**: `sigv4`
- **Signature**: `def get_configured_table_association_analysis_rule(membership_identifier: str, configured_table_association_identifier: str, analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`, `configured_table_association_identifier`, `analysis_rule_type`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `configured_table_association_identifier` — path `configuredTableAssociationIdentifier` · `analysis_rule_type` — path `analysisRuleType`
- **Returns (parsed)**: `GetConfiguredTableAssociationAnalysisRuleOutput`
- **Returns (raw)**: `ApiResult[GetConfiguredTableAssociationAnalysisRuleOutput, GetConfiguredTableAssociationAnalysisRuleErrorBody]`
- **Error**: `GetConfiguredTableAssociationAnalysisRuleErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AnalysisRuleTypeVariantUrhsjbOrStr` | `amazon_clean_rooms/models/enums/analysis_rule_type_variant_urhsjb.py` |
| `GetConfiguredTableAssociationAnalysisRuleOutput` | `amazon_clean_rooms/models/get_configured_table_association_analysis_rule_output.py` |
| `GetConfiguredTableAssociationAnalysisRuleErrorBody` | `amazon_clean_rooms/errors/get_configured_table_association_analysis_rule_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.analysisrule_api.get_intermediate_table_analysis_rule

- **Route**: `GET /memberships/{membershipIdentifier}/intermediateTables/{intermediateTableIdentifier}/analysisRule/{analysisRuleType}`
- **Auth**: `sigv4`
- **Signature**: `def get_intermediate_table_analysis_rule(membership_identifier: str, intermediate_table_identifier: str, analysis_rule_type: AnalysisRuleTypeWithoutAggregationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`, `intermediate_table_identifier`, `analysis_rule_type`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `intermediate_table_identifier` — path `intermediateTableIdentifier` · `analysis_rule_type` — path `analysisRuleType`
- **Returns (parsed)**: `GetIntermediateTableAnalysisRuleOutput`
- **Returns (raw)**: `ApiResult[GetIntermediateTableAnalysisRuleOutput, GetIntermediateTableAnalysisRuleErrorBody]`
- **Error**: `GetIntermediateTableAnalysisRuleErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AnalysisRuleTypeWithoutAggregationOrStr` | `amazon_clean_rooms/models/enums/analysis_rule_type_without_aggregation.py` |
| `GetIntermediateTableAnalysisRuleOutput` | `amazon_clean_rooms/models/get_intermediate_table_analysis_rule_output.py` |
| `GetIntermediateTableAnalysisRuleErrorBody` | `amazon_clean_rooms/errors/get_intermediate_table_analysis_rule_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.analysisrule_api.get_schema_analysis_rule

- **Route**: `GET /collaborations/{collaborationIdentifier}/schemas/{name}/analysisRule/{type}`
- **Auth**: `sigv4`
- **Signature**: `def get_schema_analysis_rule(collaboration_identifier: str, name: str, type_: TypeGetSchemaAnalysisRuleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `collaboration_identifier`, `name`, `type_`
- **Params**: `collaboration_identifier` — path `collaborationIdentifier` · `name` — path · `type_` — path `type`
- **Returns (parsed)**: `GetSchemaAnalysisRuleOutput`
- **Returns (raw)**: `ApiResult[GetSchemaAnalysisRuleOutput, GetSchemaAnalysisRuleErrorBody]`
- **Error**: `GetSchemaAnalysisRuleErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TypeGetSchemaAnalysisRuleOrStr` | `amazon_clean_rooms/models/enums/type_get_schema_analysis_rule.py` |
| `GetSchemaAnalysisRuleOutput` | `amazon_clean_rooms/models/get_schema_analysis_rule_output.py` |
| `GetSchemaAnalysisRuleErrorBody` | `amazon_clean_rooms/errors/get_schema_analysis_rule_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.analysisrule_api.update_configured_table_analysis_rule

- **Route**: `PATCH /configuredTables/{configuredTableIdentifier}/analysisRule/{analysisRuleType}`
- **Auth**: `sigv4`
- **Signature**: `def update_configured_table_analysis_rule(configured_table_identifier: str, analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr, *, body: ConfiguredTablesAnalysisRuleRequestUpdateConfiguredTableAnalysisRule | ConfiguredTablesAnalysisRuleRequestUpdateConfiguredTableAnalysisRuleDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `configured_table_identifier`, `analysis_rule_type`
- **Params**: `configured_table_identifier` — path `configuredTableIdentifier` · `analysis_rule_type` — path `analysisRuleType` · `body` — JSON body
- **Returns (parsed)**: `UpdateConfiguredTableAnalysisRuleOutput`
- **Returns (raw)**: `ApiResult[UpdateConfiguredTableAnalysisRuleOutput, UpdateConfiguredTableAnalysisRuleErrorBody]`
- **Error**: `UpdateConfiguredTableAnalysisRuleErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AnalysisRuleTypeVariantUrhsjbOrStr` | `amazon_clean_rooms/models/enums/analysis_rule_type_variant_urhsjb.py` |
| `ConfiguredTablesAnalysisRuleRequestUpdateConfiguredTableAnalysisRule` | `amazon_clean_rooms/models/configured_tables_analysis_rule_request_update_configured_table_analysis_rule.py` |
| `ConfiguredTablesAnalysisRuleRequestUpdateConfiguredTableAnalysisRuleDict` | `amazon_clean_rooms/models/configured_tables_analysis_rule_request_update_configured_table_analysis_rule.py` |
| `UpdateConfiguredTableAnalysisRuleOutput` | `amazon_clean_rooms/models/update_configured_table_analysis_rule_output.py` |
| `UpdateConfiguredTableAnalysisRuleErrorBody` | `amazon_clean_rooms/errors/update_configured_table_analysis_rule_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_clean_rooms/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_clean_rooms/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.analysisrule_api.update_configured_table_association_analysis_rule

- **Route**: `PATCH /memberships/{membershipIdentifier}/configuredTableAssociations/{configuredTableAssociationIdentifier}/analysisRule/{analysisRuleType}`
- **Auth**: `sigv4`
- **Signature**: `def update_configured_table_association_analysis_rule(membership_identifier: str, configured_table_association_identifier: str, analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr, *, body: MembershipsConfiguredTableAssociationsAnalysisRuleAnalysisRuleTypeRequest | MembershipsConfiguredTableAssociationsAnalysisRuleAnalysisRuleTypeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`, `configured_table_association_identifier`, `analysis_rule_type`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `configured_table_association_identifier` — path `configuredTableAssociationIdentifier` · `analysis_rule_type` — path `analysisRuleType` · `body` — JSON body
- **Returns (parsed)**: `UpdateConfiguredTableAssociationAnalysisRuleOutput`
- **Returns (raw)**: `ApiResult[UpdateConfiguredTableAssociationAnalysisRuleOutput, UpdateConfiguredTableAssociationAnalysisRuleErrorBody]`
- **Error**: `UpdateConfiguredTableAssociationAnalysisRuleErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AnalysisRuleTypeVariantUrhsjbOrStr` | `amazon_clean_rooms/models/enums/analysis_rule_type_variant_urhsjb.py` |
| `MembershipsConfiguredTableAssociationsAnalysisRuleAnalysisRuleTypeRequest` | `amazon_clean_rooms/models/memberships_configured_table_associations_analysis_rule_analysis_rule_type_request.py` |
| `MembershipsConfiguredTableAssociationsAnalysisRuleAnalysisRuleTypeRequestDict` | `amazon_clean_rooms/models/memberships_configured_table_associations_analysis_rule_analysis_rule_type_request.py` |
| `UpdateConfiguredTableAssociationAnalysisRuleOutput` | `amazon_clean_rooms/models/update_configured_table_association_analysis_rule_output.py` |
| `UpdateConfiguredTableAssociationAnalysisRuleErrorBody` | `amazon_clean_rooms/errors/update_configured_table_association_analysis_rule_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_clean_rooms/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.analysisrule_api.update_intermediate_table_analysis_rule

- **Route**: `PATCH /memberships/{membershipIdentifier}/intermediateTables/{intermediateTableIdentifier}/analysisRule/{analysisRuleType}`
- **Auth**: `sigv4`
- **Signature**: `def update_intermediate_table_analysis_rule(membership_identifier: str, intermediate_table_identifier: str, analysis_rule_type: AnalysisRuleTypeWithoutAggregationOrStr, *, body: MembershipsIntermediateTablesAnalysisRuleAnalysisRuleTypeRequest | MembershipsIntermediateTablesAnalysisRuleAnalysisRuleTypeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`, `intermediate_table_identifier`, `analysis_rule_type`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `intermediate_table_identifier` — path `intermediateTableIdentifier` · `analysis_rule_type` — path `analysisRuleType` · `body` — JSON body
- **Returns (parsed)**: `UpdateIntermediateTableAnalysisRuleOutput`
- **Returns (raw)**: `ApiResult[UpdateIntermediateTableAnalysisRuleOutput, UpdateIntermediateTableAnalysisRuleErrorBody]`
- **Error**: `UpdateIntermediateTableAnalysisRuleErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AnalysisRuleTypeWithoutAggregationOrStr` | `amazon_clean_rooms/models/enums/analysis_rule_type_without_aggregation.py` |
| `MembershipsIntermediateTablesAnalysisRuleAnalysisRuleTypeRequest` | `amazon_clean_rooms/models/memberships_intermediate_tables_analysis_rule_analysis_rule_type_request.py` |
| `MembershipsIntermediateTablesAnalysisRuleAnalysisRuleTypeRequestDict` | `amazon_clean_rooms/models/memberships_intermediate_tables_analysis_rule_analysis_rule_type_request.py` |
| `UpdateIntermediateTableAnalysisRuleOutput` | `amazon_clean_rooms/models/update_intermediate_table_analysis_rule_output.py` |
| `UpdateIntermediateTableAnalysisRuleErrorBody` | `amazon_clean_rooms/errors/update_intermediate_table_analysis_rule_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_clean_rooms/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

