<!-- Generated file — do not edit; regenerated with the SDK. -->

# Changerequests — operations

Accessor: `client.changerequests` · Source: `amazon_clean_rooms/apis/changerequests.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.changerequests.create_collaboration_change_request

- **Route**: `POST /collaborations/{collaborationIdentifier}/changeRequests`
- **Auth**: `sigv4`
- **Signature**: `def create_collaboration_change_request(collaboration_identifier: str, *, body: CollaborationsChangeRequestsRequest | CollaborationsChangeRequestsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `collaboration_identifier`
- **Params**: `collaboration_identifier` — path `collaborationIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateCollaborationChangeRequestOutput`
- **Returns (raw)**: `ApiResult[CreateCollaborationChangeRequestOutput, CreateCollaborationChangeRequestErrorBody]`
- **Error**: `CreateCollaborationChangeRequestErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CollaborationsChangeRequestsRequest` | `amazon_clean_rooms/models/collaborations_change_requests_request.py` |
| `CollaborationsChangeRequestsRequestDict` | `amazon_clean_rooms/models/collaborations_change_requests_request.py` |
| `CreateCollaborationChangeRequestOutput` | `amazon_clean_rooms/models/create_collaboration_change_request_output.py` |
| `CreateCollaborationChangeRequestErrorBody` | `amazon_clean_rooms/errors/create_collaboration_change_request_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_clean_rooms/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_clean_rooms/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.changerequests.get_collaboration_change_request

- **Route**: `GET /collaborations/{collaborationIdentifier}/changeRequests/{changeRequestIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_collaboration_change_request(collaboration_identifier: str, change_request_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `collaboration_identifier`, `change_request_identifier`
- **Params**: `collaboration_identifier` — path `collaborationIdentifier` · `change_request_identifier` — path `changeRequestIdentifier`
- **Returns (parsed)**: `GetCollaborationChangeRequestOutput`
- **Returns (raw)**: `ApiResult[GetCollaborationChangeRequestOutput, GetCollaborationChangeRequestErrorBody]`
- **Error**: `GetCollaborationChangeRequestErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCollaborationChangeRequestOutput` | `amazon_clean_rooms/models/get_collaboration_change_request_output.py` |
| `GetCollaborationChangeRequestErrorBody` | `amazon_clean_rooms/errors/get_collaboration_change_request_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.changerequests.list_collaboration_change_requests

- **Route**: `GET /collaborations/{collaborationIdentifier}/changeRequests`
- **Auth**: `sigv4`
- **Signature**: `def list_collaboration_change_requests(collaboration_identifier: str, *, status: StatusListCollaborationChangeRequestsOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `collaboration_identifier`
- **Params**: `collaboration_identifier` — path `collaborationIdentifier` · `status` — query · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListCollaborationChangeRequestsOutput`
- **Returns (raw)**: `ApiResult[ListCollaborationChangeRequestsOutput, ListCollaborationChangeRequestsErrorBody]`
- **Error**: `ListCollaborationChangeRequestsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusListCollaborationChangeRequestsOrStr` | `amazon_clean_rooms/models/enums/status_list_collaboration_change_requests.py` |
| `ListCollaborationChangeRequestsOutput` | `amazon_clean_rooms/models/list_collaboration_change_requests_output.py` |
| `ListCollaborationChangeRequestsErrorBody` | `amazon_clean_rooms/errors/list_collaboration_change_requests_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.changerequests.update_collaboration_change_request

- **Route**: `PATCH /collaborations/{collaborationIdentifier}/changeRequests/{changeRequestIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def update_collaboration_change_request(collaboration_identifier: str, change_request_identifier: str, *, body: CollaborationsChangeRequestsRequestUpdateCollaborationChangeRequest | CollaborationsChangeRequestsRequestUpdateCollaborationChangeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `collaboration_identifier`, `change_request_identifier`
- **Params**: `collaboration_identifier` — path `collaborationIdentifier` · `change_request_identifier` — path `changeRequestIdentifier` · `body` — JSON body
- **Returns (parsed)**: `UpdateCollaborationChangeRequestOutput`
- **Returns (raw)**: `ApiResult[UpdateCollaborationChangeRequestOutput, UpdateCollaborationChangeRequestErrorBody]`
- **Error**: `UpdateCollaborationChangeRequestErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CollaborationsChangeRequestsRequestUpdateCollaborationChangeRequest` | `amazon_clean_rooms/models/collaborations_change_requests_request_update_collaboration_change_request.py` |
| `CollaborationsChangeRequestsRequestUpdateCollaborationChangeRequestDict` | `amazon_clean_rooms/models/collaborations_change_requests_request_update_collaboration_change_request.py` |
| `UpdateCollaborationChangeRequestOutput` | `amazon_clean_rooms/models/update_collaboration_change_request_output.py` |
| `UpdateCollaborationChangeRequestErrorBody` | `amazon_clean_rooms/errors/update_collaboration_change_request_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_clean_rooms/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

