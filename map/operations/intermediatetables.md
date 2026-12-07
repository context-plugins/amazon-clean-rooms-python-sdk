<!-- Generated file — do not edit; regenerated with the SDK. -->

# Intermediatetables — operations

Accessor: `client.intermediatetables` · Source: `amazon_clean_rooms/apis/intermediatetables.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.intermediatetables.create_intermediate_table

- **Route**: `POST /memberships/{membershipIdentifier}/intermediateTables`
- **Auth**: `sigv4`
- **Signature**: `def create_intermediate_table(membership_identifier: str, *, body: MembershipsIntermediateTablesRequest | MembershipsIntermediateTablesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateIntermediateTableOutput`
- **Returns (raw)**: `ApiResult[CreateIntermediateTableOutput, CreateIntermediateTableErrorBody]`
- **Error**: `CreateIntermediateTableErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MembershipsIntermediateTablesRequest` | `amazon_clean_rooms/models/memberships_intermediate_tables_request.py` |
| `MembershipsIntermediateTablesRequestDict` | `amazon_clean_rooms/models/memberships_intermediate_tables_request.py` |
| `CreateIntermediateTableOutput` | `amazon_clean_rooms/models/create_intermediate_table_output.py` |
| `CreateIntermediateTableErrorBody` | `amazon_clean_rooms/errors/create_intermediate_table_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_clean_rooms/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_clean_rooms/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.intermediatetables.delete_intermediate_table

- **Route**: `DELETE /memberships/{membershipIdentifier}/intermediateTables/{intermediateTableIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def delete_intermediate_table(membership_identifier: str, intermediate_table_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`, `intermediate_table_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `intermediate_table_identifier` — path `intermediateTableIdentifier`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteIntermediateTableErrorBody]`
- **Error**: `DeleteIntermediateTableErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteIntermediateTableErrorBody` | `amazon_clean_rooms/errors/delete_intermediate_table_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_clean_rooms/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.intermediatetables.get_intermediate_table

- **Route**: `GET /memberships/{membershipIdentifier}/intermediateTables/{intermediateTableIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_intermediate_table(intermediate_table_identifier: str, membership_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `intermediate_table_identifier`, `membership_identifier`
- **Params**: `intermediate_table_identifier` — path `intermediateTableIdentifier` · `membership_identifier` — path `membershipIdentifier`
- **Returns (parsed)**: `GetIntermediateTableOutput`
- **Returns (raw)**: `ApiResult[GetIntermediateTableOutput, GetIntermediateTableErrorBody]`
- **Error**: `GetIntermediateTableErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetIntermediateTableOutput` | `amazon_clean_rooms/models/get_intermediate_table_output.py` |
| `GetIntermediateTableErrorBody` | `amazon_clean_rooms/errors/get_intermediate_table_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.intermediatetables.list_intermediate_tables

- **Route**: `GET /memberships/{membershipIdentifier}/intermediateTables`
- **Auth**: `sigv4`
- **Signature**: `def list_intermediate_tables(membership_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListIntermediateTablesOutput`
- **Returns (raw)**: `ApiResult[ListIntermediateTablesOutput, ListIntermediateTablesErrorBody]`
- **Error**: `ListIntermediateTablesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListIntermediateTablesOutput` | `amazon_clean_rooms/models/list_intermediate_tables_output.py` |
| `ListIntermediateTablesErrorBody` | `amazon_clean_rooms/errors/list_intermediate_tables_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.intermediatetables.update_intermediate_table

- **Route**: `PATCH /memberships/{membershipIdentifier}/intermediateTables/{intermediateTableIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def update_intermediate_table(intermediate_table_identifier: str, membership_identifier: str, *, body: MembershipsIntermediateTablesRequestUpdateIntermediateTable | MembershipsIntermediateTablesRequestUpdateIntermediateTableDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `intermediate_table_identifier`, `membership_identifier`
- **Params**: `intermediate_table_identifier` — path `intermediateTableIdentifier` · `membership_identifier` — path `membershipIdentifier` · `body` — JSON body
- **Returns (parsed)**: `UpdateIntermediateTableOutput`
- **Returns (raw)**: `ApiResult[UpdateIntermediateTableOutput, UpdateIntermediateTableErrorBody]`
- **Error**: `UpdateIntermediateTableErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MembershipsIntermediateTablesRequestUpdateIntermediateTable` | `amazon_clean_rooms/models/memberships_intermediate_tables_request_update_intermediate_table.py` |
| `MembershipsIntermediateTablesRequestUpdateIntermediateTableDict` | `amazon_clean_rooms/models/memberships_intermediate_tables_request_update_intermediate_table.py` |
| `UpdateIntermediateTableOutput` | `amazon_clean_rooms/models/update_intermediate_table_output.py` |
| `UpdateIntermediateTableErrorBody` | `amazon_clean_rooms/errors/update_intermediate_table_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

