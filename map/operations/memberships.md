<!-- Generated file — do not edit; regenerated with the SDK. -->

# Memberships — operations

Accessor: `client.memberships` · Source: `amazon_clean_rooms/apis/memberships.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.memberships.create_membership

- **Route**: `POST /memberships`
- **Auth**: `sigv4`
- **Signature**: `def create_membership(*, body: MembershipsRequest | MembershipsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateMembershipOutput`
- **Returns (raw)**: `ApiResult[CreateMembershipOutput, CreateMembershipErrorBody]`
- **Error**: `CreateMembershipErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MembershipsRequest` | `amazon_clean_rooms/models/memberships_request.py` |
| `MembershipsRequestDict` | `amazon_clean_rooms/models/memberships_request.py` |
| `CreateMembershipOutput` | `amazon_clean_rooms/models/create_membership_output.py` |
| `CreateMembershipErrorBody` | `amazon_clean_rooms/errors/create_membership_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_clean_rooms/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_clean_rooms/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.memberships.delete_membership

- **Route**: `DELETE /memberships/{membershipIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def delete_membership(membership_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteMembershipErrorBody]`
- **Error**: `DeleteMembershipErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteMembershipErrorBody` | `amazon_clean_rooms/errors/delete_membership_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_clean_rooms/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.memberships.get_membership

- **Route**: `GET /memberships/{membershipIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_membership(membership_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier`
- **Returns (parsed)**: `GetMembershipOutput`
- **Returns (raw)**: `ApiResult[GetMembershipOutput, GetMembershipErrorBody]`
- **Error**: `GetMembershipErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetMembershipOutput` | `amazon_clean_rooms/models/get_membership_output.py` |
| `GetMembershipErrorBody` | `amazon_clean_rooms/errors/get_membership_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.memberships.list_memberships

- **Route**: `GET /memberships`
- **Auth**: `sigv4`
- **Signature**: `def list_memberships(*, next_token: str | None = None, max_results: int | None = None, status: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults` · `status` — query
- **Returns (parsed)**: `ListMembershipsOutput`
- **Returns (raw)**: `ApiResult[ListMembershipsOutput, ListMembershipsErrorBody]`
- **Error**: `ListMembershipsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListMembershipsOutput` | `amazon_clean_rooms/models/list_memberships_output.py` |
| `ListMembershipsErrorBody` | `amazon_clean_rooms/errors/list_memberships_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.memberships.update_membership

- **Route**: `PATCH /memberships/{membershipIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def update_membership(membership_identifier: str, *, body: MembershipsRequestUpdateMembership | MembershipsRequestUpdateMembershipDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `body` — JSON body
- **Returns (parsed)**: `UpdateMembershipOutput`
- **Returns (raw)**: `ApiResult[UpdateMembershipOutput, UpdateMembershipErrorBody]`
- **Error**: `UpdateMembershipErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MembershipsRequestUpdateMembership` | `amazon_clean_rooms/models/memberships_request_update_membership.py` |
| `MembershipsRequestUpdateMembershipDict` | `amazon_clean_rooms/models/memberships_request_update_membership.py` |
| `UpdateMembershipOutput` | `amazon_clean_rooms/models/update_membership_output.py` |
| `UpdateMembershipErrorBody` | `amazon_clean_rooms/errors/update_membership_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_clean_rooms/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

