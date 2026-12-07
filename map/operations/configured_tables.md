<!-- Generated file — do not edit; regenerated with the SDK. -->

# ConfiguredTables — operations

Accessor: `client.configured_tables` · Source: `amazon_clean_rooms/apis/configured_tables.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.configured_tables.create_configured_table

- **Route**: `POST /configuredTables`
- **Auth**: `sigv4`
- **Signature**: `def create_configured_table(*, body: ConfiguredTablesRequest | ConfiguredTablesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateConfiguredTableOutput`
- **Returns (raw)**: `ApiResult[CreateConfiguredTableOutput, CreateConfiguredTableErrorBody]`
- **Error**: `CreateConfiguredTableErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ConfiguredTablesRequest` | `amazon_clean_rooms/models/configured_tables_request.py` |
| `ConfiguredTablesRequestDict` | `amazon_clean_rooms/models/configured_tables_request.py` |
| `CreateConfiguredTableOutput` | `amazon_clean_rooms/models/create_configured_table_output.py` |
| `CreateConfiguredTableErrorBody` | `amazon_clean_rooms/errors/create_configured_table_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_clean_rooms/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_clean_rooms/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.configured_tables.delete_configured_table

- **Route**: `DELETE /configuredTables/{configuredTableIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def delete_configured_table(configured_table_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `configured_table_identifier`
- **Params**: `configured_table_identifier` — path `configuredTableIdentifier`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteConfiguredTableErrorBody]`
- **Error**: `DeleteConfiguredTableErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteConfiguredTableErrorBody` | `amazon_clean_rooms/errors/delete_configured_table_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_clean_rooms/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.configured_tables.get_configured_table

- **Route**: `GET /configuredTables/{configuredTableIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_configured_table(configured_table_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `configured_table_identifier`
- **Params**: `configured_table_identifier` — path `configuredTableIdentifier`
- **Returns (parsed)**: `GetConfiguredTableOutput`
- **Returns (raw)**: `ApiResult[GetConfiguredTableOutput, GetConfiguredTableErrorBody]`
- **Error**: `GetConfiguredTableErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetConfiguredTableOutput` | `amazon_clean_rooms/models/get_configured_table_output.py` |
| `GetConfiguredTableErrorBody` | `amazon_clean_rooms/errors/get_configured_table_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.configured_tables.list_configured_tables

- **Route**: `GET /configuredTables`
- **Auth**: `sigv4`
- **Signature**: `def list_configured_tables(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListConfiguredTablesOutput`
- **Returns (raw)**: `ApiResult[ListConfiguredTablesOutput, ListConfiguredTablesErrorBody]`
- **Error**: `ListConfiguredTablesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListConfiguredTablesOutput` | `amazon_clean_rooms/models/list_configured_tables_output.py` |
| `ListConfiguredTablesErrorBody` | `amazon_clean_rooms/errors/list_configured_tables_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.configured_tables.update_configured_table

- **Route**: `PATCH /configuredTables/{configuredTableIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def update_configured_table(configured_table_identifier: str, *, body: ConfiguredTablesRequestUpdateConfiguredTable | ConfiguredTablesRequestUpdateConfiguredTableDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `configured_table_identifier`
- **Params**: `configured_table_identifier` — path `configuredTableIdentifier` · `body` — JSON body
- **Returns (parsed)**: `UpdateConfiguredTableOutput`
- **Returns (raw)**: `ApiResult[UpdateConfiguredTableOutput, UpdateConfiguredTableErrorBody]`
- **Error**: `UpdateConfiguredTableErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ConfiguredTablesRequestUpdateConfiguredTable` | `amazon_clean_rooms/models/configured_tables_request_update_configured_table.py` |
| `ConfiguredTablesRequestUpdateConfiguredTableDict` | `amazon_clean_rooms/models/configured_tables_request_update_configured_table.py` |
| `UpdateConfiguredTableOutput` | `amazon_clean_rooms/models/update_configured_table_output.py` |
| `UpdateConfiguredTableErrorBody` | `amazon_clean_rooms/errors/update_configured_table_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_clean_rooms/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_clean_rooms/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

