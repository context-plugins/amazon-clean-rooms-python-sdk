<!-- Generated file — do not edit; regenerated with the SDK. -->

# ProtectedQueries — operations

Accessor: `client.protected_queries` · Source: `amazon_clean_rooms/apis/protected_queries.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.protected_queries.get_protected_query

- **Route**: `GET /memberships/{membershipIdentifier}/protectedQueries/{protectedQueryIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_protected_query(membership_identifier: str, protected_query_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`, `protected_query_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `protected_query_identifier` — path `protectedQueryIdentifier`
- **Returns (parsed)**: `GetProtectedQueryOutput`
- **Returns (raw)**: `ApiResult[GetProtectedQueryOutput, GetProtectedQueryErrorBody]`
- **Error**: `GetProtectedQueryErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetProtectedQueryOutput` | `amazon_clean_rooms/models/get_protected_query_output.py` |
| `GetProtectedQueryErrorBody` | `amazon_clean_rooms/errors/get_protected_query_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.protected_queries.list_protected_queries

- **Route**: `GET /memberships/{membershipIdentifier}/protectedQueries`
- **Auth**: `sigv4`
- **Signature**: `def list_protected_queries(membership_identifier: str, *, status: str | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `status` — query · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListProtectedQueriesOutput`
- **Returns (raw)**: `ApiResult[ListProtectedQueriesOutput, ListProtectedQueriesErrorBody]`
- **Error**: `ListProtectedQueriesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListProtectedQueriesOutput` | `amazon_clean_rooms/models/list_protected_queries_output.py` |
| `ListProtectedQueriesErrorBody` | `amazon_clean_rooms/errors/list_protected_queries_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.protected_queries.start_protected_query

- **Route**: `POST /memberships/{membershipIdentifier}/protectedQueries`
- **Auth**: `sigv4`
- **Signature**: `def start_protected_query(membership_identifier: str, *, body: MembershipsProtectedQueriesRequestStartProtectedQuery | MembershipsProtectedQueriesRequestStartProtectedQueryDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `body` — JSON body
- **Returns (parsed)**: `StartProtectedQueryOutput`
- **Returns (raw)**: `ApiResult[StartProtectedQueryOutput, StartProtectedQueryErrorBody]`
- **Error**: `StartProtectedQueryErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MembershipsProtectedQueriesRequestStartProtectedQuery` | `amazon_clean_rooms/models/memberships_protected_queries_request_start_protected_query.py` |
| `MembershipsProtectedQueriesRequestStartProtectedQueryDict` | `amazon_clean_rooms/models/memberships_protected_queries_request_start_protected_query.py` |
| `StartProtectedQueryOutput` | `amazon_clean_rooms/models/start_protected_query_output.py` |
| `StartProtectedQueryErrorBody` | `amazon_clean_rooms/errors/start_protected_query_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_clean_rooms/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.protected_queries.update_protected_query

- **Route**: `PATCH /memberships/{membershipIdentifier}/protectedQueries/{protectedQueryIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def update_protected_query(membership_identifier: str, protected_query_identifier: str, *, body: MembershipsProtectedQueriesRequest | MembershipsProtectedQueriesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`, `protected_query_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `protected_query_identifier` — path `protectedQueryIdentifier` · `body` — JSON body
- **Returns (parsed)**: `UpdateProtectedQueryOutput`
- **Returns (raw)**: `ApiResult[UpdateProtectedQueryOutput, UpdateProtectedQueryErrorBody]`
- **Error**: `UpdateProtectedQueryErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MembershipsProtectedQueriesRequest` | `amazon_clean_rooms/models/memberships_protected_queries_request.py` |
| `MembershipsProtectedQueriesRequestDict` | `amazon_clean_rooms/models/memberships_protected_queries_request.py` |
| `UpdateProtectedQueryOutput` | `amazon_clean_rooms/models/update_protected_query_output.py` |
| `UpdateProtectedQueryErrorBody` | `amazon_clean_rooms/errors/update_protected_query_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_clean_rooms/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

