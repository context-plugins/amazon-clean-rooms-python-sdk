<!-- Generated file — do not edit; regenerated with the SDK. -->

# Collaborations — operations

Accessor: `client.collaborations` · Source: `amazon_clean_rooms/apis/collaborations.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.collaborations.create_collaboration

- **Route**: `POST /collaborations`
- **Auth**: `sigv4`
- **Signature**: `def create_collaboration(*, body: CollaborationsRequest | CollaborationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateCollaborationOutput`
- **Returns (raw)**: `ApiResult[CreateCollaborationOutput, CreateCollaborationErrorBody]`
- **Error**: `CreateCollaborationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CollaborationsRequest` | `amazon_clean_rooms/models/collaborations_request.py` |
| `CollaborationsRequestDict` | `amazon_clean_rooms/models/collaborations_request.py` |
| `CreateCollaborationOutput` | `amazon_clean_rooms/models/create_collaboration_output.py` |
| `CreateCollaborationErrorBody` | `amazon_clean_rooms/errors/create_collaboration_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_clean_rooms/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.collaborations.delete_collaboration

- **Route**: `DELETE /collaborations/{collaborationIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def delete_collaboration(collaboration_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `collaboration_identifier`
- **Params**: `collaboration_identifier` — path `collaborationIdentifier`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteCollaborationErrorBody]`
- **Error**: `DeleteCollaborationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCollaborationErrorBody` | `amazon_clean_rooms/errors/delete_collaboration_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.collaborations.get_collaboration

- **Route**: `GET /collaborations/{collaborationIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_collaboration(collaboration_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `collaboration_identifier`
- **Params**: `collaboration_identifier` — path `collaborationIdentifier`
- **Returns (parsed)**: `GetCollaborationOutput`
- **Returns (raw)**: `ApiResult[GetCollaborationOutput, GetCollaborationErrorBody]`
- **Error**: `GetCollaborationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCollaborationOutput` | `amazon_clean_rooms/models/get_collaboration_output.py` |
| `GetCollaborationErrorBody` | `amazon_clean_rooms/errors/get_collaboration_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.collaborations.list_collaborations

- **Route**: `GET /collaborations`
- **Auth**: `sigv4`
- **Signature**: `def list_collaborations(*, next_token: str | None = None, max_results: int | None = None, member_status: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults` · `member_status` — query `memberStatus`
- **Returns (parsed)**: `ListCollaborationsOutput`
- **Returns (raw)**: `ApiResult[ListCollaborationsOutput, ListCollaborationsErrorBody]`
- **Error**: `ListCollaborationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListCollaborationsOutput` | `amazon_clean_rooms/models/list_collaborations_output.py` |
| `ListCollaborationsErrorBody` | `amazon_clean_rooms/errors/list_collaborations_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.collaborations.update_collaboration

- **Route**: `PATCH /collaborations/{collaborationIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def update_collaboration(collaboration_identifier: str, *, body: CollaborationsRequestUpdateCollaboration | CollaborationsRequestUpdateCollaborationDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `collaboration_identifier`
- **Params**: `collaboration_identifier` — path `collaborationIdentifier` · `body` — JSON body
- **Returns (parsed)**: `UpdateCollaborationOutput`
- **Returns (raw)**: `ApiResult[UpdateCollaborationOutput, UpdateCollaborationErrorBody]`
- **Error**: `UpdateCollaborationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CollaborationsRequestUpdateCollaboration` | `amazon_clean_rooms/models/collaborations_request_update_collaboration.py` |
| `CollaborationsRequestUpdateCollaborationDict` | `amazon_clean_rooms/models/collaborations_request_update_collaboration.py` |
| `UpdateCollaborationOutput` | `amazon_clean_rooms/models/update_collaboration_output.py` |
| `UpdateCollaborationErrorBody` | `amazon_clean_rooms/errors/update_collaboration_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

