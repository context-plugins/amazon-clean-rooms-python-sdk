<!-- Generated file — do not edit; regenerated with the SDK. -->

# Privacybudgettemplates — operations

Accessor: `client.privacybudgettemplates` · Source: `amazon_clean_rooms/apis/privacybudgettemplates.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.privacybudgettemplates.create_privacy_budget_template

- **Route**: `POST /memberships/{membershipIdentifier}/privacybudgettemplates`
- **Auth**: `sigv4`
- **Signature**: `def create_privacy_budget_template(membership_identifier: str, *, body: MembershipsPrivacybudgettemplatesRequest | MembershipsPrivacybudgettemplatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreatePrivacyBudgetTemplateOutput`
- **Returns (raw)**: `ApiResult[CreatePrivacyBudgetTemplateOutput, CreatePrivacyBudgetTemplateErrorBody]`
- **Error**: `CreatePrivacyBudgetTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MembershipsPrivacybudgettemplatesRequest` | `amazon_clean_rooms/models/memberships_privacybudgettemplates_request.py` |
| `MembershipsPrivacybudgettemplatesRequestDict` | `amazon_clean_rooms/models/memberships_privacybudgettemplates_request.py` |
| `CreatePrivacyBudgetTemplateOutput` | `amazon_clean_rooms/models/create_privacy_budget_template_output.py` |
| `CreatePrivacyBudgetTemplateErrorBody` | `amazon_clean_rooms/errors/create_privacy_budget_template_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_clean_rooms/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_clean_rooms/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.privacybudgettemplates.delete_privacy_budget_template

- **Route**: `DELETE /memberships/{membershipIdentifier}/privacybudgettemplates/{privacyBudgetTemplateIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def delete_privacy_budget_template(membership_identifier: str, privacy_budget_template_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`, `privacy_budget_template_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `privacy_budget_template_identifier` — path `privacyBudgetTemplateIdentifier`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeletePrivacyBudgetTemplateErrorBody]`
- **Error**: `DeletePrivacyBudgetTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePrivacyBudgetTemplateErrorBody` | `amazon_clean_rooms/errors/delete_privacy_budget_template_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.privacybudgettemplates.get_collaboration_privacy_budget_template

- **Route**: `GET /collaborations/{collaborationIdentifier}/privacybudgettemplates/{privacyBudgetTemplateIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_collaboration_privacy_budget_template(collaboration_identifier: str, privacy_budget_template_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `collaboration_identifier`, `privacy_budget_template_identifier`
- **Params**: `collaboration_identifier` — path `collaborationIdentifier` · `privacy_budget_template_identifier` — path `privacyBudgetTemplateIdentifier`
- **Returns (parsed)**: `GetCollaborationPrivacyBudgetTemplateOutput`
- **Returns (raw)**: `ApiResult[GetCollaborationPrivacyBudgetTemplateOutput, GetCollaborationPrivacyBudgetTemplateErrorBody]`
- **Error**: `GetCollaborationPrivacyBudgetTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCollaborationPrivacyBudgetTemplateOutput` | `amazon_clean_rooms/models/get_collaboration_privacy_budget_template_output.py` |
| `GetCollaborationPrivacyBudgetTemplateErrorBody` | `amazon_clean_rooms/errors/get_collaboration_privacy_budget_template_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.privacybudgettemplates.get_privacy_budget_template

- **Route**: `GET /memberships/{membershipIdentifier}/privacybudgettemplates/{privacyBudgetTemplateIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_privacy_budget_template(membership_identifier: str, privacy_budget_template_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`, `privacy_budget_template_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `privacy_budget_template_identifier` — path `privacyBudgetTemplateIdentifier`
- **Returns (parsed)**: `GetPrivacyBudgetTemplateOutput`
- **Returns (raw)**: `ApiResult[GetPrivacyBudgetTemplateOutput, GetPrivacyBudgetTemplateErrorBody]`
- **Error**: `GetPrivacyBudgetTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetPrivacyBudgetTemplateOutput` | `amazon_clean_rooms/models/get_privacy_budget_template_output.py` |
| `GetPrivacyBudgetTemplateErrorBody` | `amazon_clean_rooms/errors/get_privacy_budget_template_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.privacybudgettemplates.list_collaboration_privacy_budget_templates

- **Route**: `GET /collaborations/{collaborationIdentifier}/privacybudgettemplates`
- **Auth**: `sigv4`
- **Signature**: `def list_collaboration_privacy_budget_templates(collaboration_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `collaboration_identifier`
- **Params**: `collaboration_identifier` — path `collaborationIdentifier` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListCollaborationPrivacyBudgetTemplatesOutput`
- **Returns (raw)**: `ApiResult[ListCollaborationPrivacyBudgetTemplatesOutput, ListCollaborationPrivacyBudgetTemplatesErrorBody]`
- **Error**: `ListCollaborationPrivacyBudgetTemplatesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListCollaborationPrivacyBudgetTemplatesOutput` | `amazon_clean_rooms/models/list_collaboration_privacy_budget_templates_output.py` |
| `ListCollaborationPrivacyBudgetTemplatesErrorBody` | `amazon_clean_rooms/errors/list_collaboration_privacy_budget_templates_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.privacybudgettemplates.list_privacy_budget_templates

- **Route**: `GET /memberships/{membershipIdentifier}/privacybudgettemplates`
- **Auth**: `sigv4`
- **Signature**: `def list_privacy_budget_templates(membership_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListPrivacyBudgetTemplatesOutput`
- **Returns (raw)**: `ApiResult[ListPrivacyBudgetTemplatesOutput, ListPrivacyBudgetTemplatesErrorBody]`
- **Error**: `ListPrivacyBudgetTemplatesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPrivacyBudgetTemplatesOutput` | `amazon_clean_rooms/models/list_privacy_budget_templates_output.py` |
| `ListPrivacyBudgetTemplatesErrorBody` | `amazon_clean_rooms/errors/list_privacy_budget_templates_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.privacybudgettemplates.update_privacy_budget_template

- **Route**: `PATCH /memberships/{membershipIdentifier}/privacybudgettemplates/{privacyBudgetTemplateIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def update_privacy_budget_template(membership_identifier: str, privacy_budget_template_identifier: str, *, body: MembershipsPrivacybudgettemplatesRequestUpdatePrivacyBudgetTemplate | MembershipsPrivacybudgettemplatesRequestUpdatePrivacyBudgetTemplateDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`, `privacy_budget_template_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `privacy_budget_template_identifier` — path `privacyBudgetTemplateIdentifier` · `body` — JSON body
- **Returns (parsed)**: `UpdatePrivacyBudgetTemplateOutput`
- **Returns (raw)**: `ApiResult[UpdatePrivacyBudgetTemplateOutput, UpdatePrivacyBudgetTemplateErrorBody]`
- **Error**: `UpdatePrivacyBudgetTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MembershipsPrivacybudgettemplatesRequestUpdatePrivacyBudgetTemplate` | `amazon_clean_rooms/models/memberships_privacybudgettemplates_request_update_privacy_budget_template.py` |
| `MembershipsPrivacybudgettemplatesRequestUpdatePrivacyBudgetTemplateDict` | `amazon_clean_rooms/models/memberships_privacybudgettemplates_request_update_privacy_budget_template.py` |
| `UpdatePrivacyBudgetTemplateOutput` | `amazon_clean_rooms/models/update_privacy_budget_template_output.py` |
| `UpdatePrivacyBudgetTemplateErrorBody` | `amazon_clean_rooms/errors/update_privacy_budget_template_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_clean_rooms/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

