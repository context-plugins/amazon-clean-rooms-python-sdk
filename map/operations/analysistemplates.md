<!-- Generated file — do not edit; regenerated with the SDK. -->

# Analysistemplates — operations

Accessor: `client.analysistemplates` · Source: `amazon_clean_rooms/apis/analysistemplates.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.analysistemplates.create_analysis_template

- **Route**: `POST /memberships/{membershipIdentifier}/analysistemplates`
- **Auth**: `sigv4`
- **Signature**: `def create_analysis_template(membership_identifier: str, *, body: MembershipsAnalysistemplatesRequest | MembershipsAnalysistemplatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateAnalysisTemplateOutput`
- **Returns (raw)**: `ApiResult[CreateAnalysisTemplateOutput, CreateAnalysisTemplateErrorBody]`
- **Error**: `CreateAnalysisTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MembershipsAnalysistemplatesRequest` | `amazon_clean_rooms/models/memberships_analysistemplates_request.py` |
| `MembershipsAnalysistemplatesRequestDict` | `amazon_clean_rooms/models/memberships_analysistemplates_request.py` |
| `CreateAnalysisTemplateOutput` | `amazon_clean_rooms/models/create_analysis_template_output.py` |
| `CreateAnalysisTemplateErrorBody` | `amazon_clean_rooms/errors/create_analysis_template_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_clean_rooms/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_clean_rooms/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.analysistemplates.delete_analysis_template

- **Route**: `DELETE /memberships/{membershipIdentifier}/analysistemplates/{analysisTemplateIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def delete_analysis_template(membership_identifier: str, analysis_template_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`, `analysis_template_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `analysis_template_identifier` — path `analysisTemplateIdentifier`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteAnalysisTemplateErrorBody]`
- **Error**: `DeleteAnalysisTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAnalysisTemplateErrorBody` | `amazon_clean_rooms/errors/delete_analysis_template_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.analysistemplates.get_analysis_template

- **Route**: `GET /memberships/{membershipIdentifier}/analysistemplates/{analysisTemplateIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_analysis_template(membership_identifier: str, analysis_template_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`, `analysis_template_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `analysis_template_identifier` — path `analysisTemplateIdentifier`
- **Returns (parsed)**: `GetAnalysisTemplateOutput`
- **Returns (raw)**: `ApiResult[GetAnalysisTemplateOutput, GetAnalysisTemplateErrorBody]`
- **Error**: `GetAnalysisTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAnalysisTemplateOutput` | `amazon_clean_rooms/models/get_analysis_template_output.py` |
| `GetAnalysisTemplateErrorBody` | `amazon_clean_rooms/errors/get_analysis_template_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.analysistemplates.get_collaboration_analysis_template

- **Route**: `GET /collaborations/{collaborationIdentifier}/analysistemplates/{analysisTemplateArn}`
- **Auth**: `sigv4`
- **Signature**: `def get_collaboration_analysis_template(collaboration_identifier: str, analysis_template_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `collaboration_identifier`, `analysis_template_arn`
- **Params**: `collaboration_identifier` — path `collaborationIdentifier` · `analysis_template_arn` — path `analysisTemplateArn`
- **Returns (parsed)**: `GetCollaborationAnalysisTemplateOutput`
- **Returns (raw)**: `ApiResult[GetCollaborationAnalysisTemplateOutput, GetCollaborationAnalysisTemplateErrorBody]`
- **Error**: `GetCollaborationAnalysisTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCollaborationAnalysisTemplateOutput` | `amazon_clean_rooms/models/get_collaboration_analysis_template_output.py` |
| `GetCollaborationAnalysisTemplateErrorBody` | `amazon_clean_rooms/errors/get_collaboration_analysis_template_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.analysistemplates.list_analysis_templates

- **Route**: `GET /memberships/{membershipIdentifier}/analysistemplates`
- **Auth**: `sigv4`
- **Signature**: `def list_analysis_templates(membership_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListAnalysisTemplatesOutput`
- **Returns (raw)**: `ApiResult[ListAnalysisTemplatesOutput, ListAnalysisTemplatesErrorBody]`
- **Error**: `ListAnalysisTemplatesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAnalysisTemplatesOutput` | `amazon_clean_rooms/models/list_analysis_templates_output.py` |
| `ListAnalysisTemplatesErrorBody` | `amazon_clean_rooms/errors/list_analysis_templates_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.analysistemplates.list_collaboration_analysis_templates

- **Route**: `GET /collaborations/{collaborationIdentifier}/analysistemplates`
- **Auth**: `sigv4`
- **Signature**: `def list_collaboration_analysis_templates(collaboration_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `collaboration_identifier`
- **Params**: `collaboration_identifier` — path `collaborationIdentifier` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListCollaborationAnalysisTemplatesOutput`
- **Returns (raw)**: `ApiResult[ListCollaborationAnalysisTemplatesOutput, ListCollaborationAnalysisTemplatesErrorBody]`
- **Error**: `ListCollaborationAnalysisTemplatesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListCollaborationAnalysisTemplatesOutput` | `amazon_clean_rooms/models/list_collaboration_analysis_templates_output.py` |
| `ListCollaborationAnalysisTemplatesErrorBody` | `amazon_clean_rooms/errors/list_collaboration_analysis_templates_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.analysistemplates.update_analysis_template

- **Route**: `PATCH /memberships/{membershipIdentifier}/analysistemplates/{analysisTemplateIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def update_analysis_template(membership_identifier: str, analysis_template_identifier: str, *, body: MembershipsAnalysistemplatesRequestUpdateAnalysisTemplate | MembershipsAnalysistemplatesRequestUpdateAnalysisTemplateDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`, `analysis_template_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `analysis_template_identifier` — path `analysisTemplateIdentifier` · `body` — JSON body
- **Returns (parsed)**: `UpdateAnalysisTemplateOutput`
- **Returns (raw)**: `ApiResult[UpdateAnalysisTemplateOutput, UpdateAnalysisTemplateErrorBody]`
- **Error**: `UpdateAnalysisTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MembershipsAnalysistemplatesRequestUpdateAnalysisTemplate` | `amazon_clean_rooms/models/memberships_analysistemplates_request_update_analysis_template.py` |
| `MembershipsAnalysistemplatesRequestUpdateAnalysisTemplateDict` | `amazon_clean_rooms/models/memberships_analysistemplates_request_update_analysis_template.py` |
| `UpdateAnalysisTemplateOutput` | `amazon_clean_rooms/models/update_analysis_template_output.py` |
| `UpdateAnalysisTemplateErrorBody` | `amazon_clean_rooms/errors/update_analysis_template_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

