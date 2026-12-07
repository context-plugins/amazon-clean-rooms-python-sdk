<!-- Generated file — do not edit; regenerated with the SDK. -->

# Idmappingtables — operations

Accessor: `client.idmappingtables` · Source: `amazon_clean_rooms/apis/idmappingtables.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.idmappingtables.create_id_mapping_table

- **Route**: `POST /memberships/{membershipIdentifier}/idmappingtables`
- **Auth**: `sigv4`
- **Signature**: `def create_id_mapping_table(membership_identifier: str, *, body: MembershipsIdmappingtablesRequest | MembershipsIdmappingtablesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateIdMappingTableOutput`
- **Returns (raw)**: `ApiResult[CreateIdMappingTableOutput, CreateIdMappingTableErrorBody]`
- **Error**: `CreateIdMappingTableErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MembershipsIdmappingtablesRequest` | `amazon_clean_rooms/models/memberships_idmappingtables_request.py` |
| `MembershipsIdmappingtablesRequestDict` | `amazon_clean_rooms/models/memberships_idmappingtables_request.py` |
| `CreateIdMappingTableOutput` | `amazon_clean_rooms/models/create_id_mapping_table_output.py` |
| `CreateIdMappingTableErrorBody` | `amazon_clean_rooms/errors/create_id_mapping_table_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_clean_rooms/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_clean_rooms/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.idmappingtables.delete_id_mapping_table

- **Route**: `DELETE /memberships/{membershipIdentifier}/idmappingtables/{idMappingTableIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def delete_id_mapping_table(id_mapping_table_identifier: str, membership_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_mapping_table_identifier`, `membership_identifier`
- **Params**: `id_mapping_table_identifier` — path `idMappingTableIdentifier` · `membership_identifier` — path `membershipIdentifier`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteIdMappingTableErrorBody]`
- **Error**: `DeleteIdMappingTableErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteIdMappingTableErrorBody` | `amazon_clean_rooms/errors/delete_id_mapping_table_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.idmappingtables.get_id_mapping_table

- **Route**: `GET /memberships/{membershipIdentifier}/idmappingtables/{idMappingTableIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_id_mapping_table(id_mapping_table_identifier: str, membership_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_mapping_table_identifier`, `membership_identifier`
- **Params**: `id_mapping_table_identifier` — path `idMappingTableIdentifier` · `membership_identifier` — path `membershipIdentifier`
- **Returns (parsed)**: `GetIdMappingTableOutput`
- **Returns (raw)**: `ApiResult[GetIdMappingTableOutput, GetIdMappingTableErrorBody]`
- **Error**: `GetIdMappingTableErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetIdMappingTableOutput` | `amazon_clean_rooms/models/get_id_mapping_table_output.py` |
| `GetIdMappingTableErrorBody` | `amazon_clean_rooms/errors/get_id_mapping_table_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.idmappingtables.list_id_mapping_tables

- **Route**: `GET /memberships/{membershipIdentifier}/idmappingtables`
- **Auth**: `sigv4`
- **Signature**: `def list_id_mapping_tables(membership_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListIdMappingTablesOutput`
- **Returns (raw)**: `ApiResult[ListIdMappingTablesOutput, ListIdMappingTablesErrorBody]`
- **Error**: `ListIdMappingTablesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListIdMappingTablesOutput` | `amazon_clean_rooms/models/list_id_mapping_tables_output.py` |
| `ListIdMappingTablesErrorBody` | `amazon_clean_rooms/errors/list_id_mapping_tables_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.idmappingtables.update_id_mapping_table

- **Route**: `PATCH /memberships/{membershipIdentifier}/idmappingtables/{idMappingTableIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def update_id_mapping_table(id_mapping_table_identifier: str, membership_identifier: str, *, body: MembershipsIdmappingtablesRequestUpdateIdMappingTable | MembershipsIdmappingtablesRequestUpdateIdMappingTableDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_mapping_table_identifier`, `membership_identifier`
- **Params**: `id_mapping_table_identifier` — path `idMappingTableIdentifier` · `membership_identifier` — path `membershipIdentifier` · `body` — JSON body
- **Returns (parsed)**: `UpdateIdMappingTableOutput`
- **Returns (raw)**: `ApiResult[UpdateIdMappingTableOutput, UpdateIdMappingTableErrorBody]`
- **Error**: `UpdateIdMappingTableErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MembershipsIdmappingtablesRequestUpdateIdMappingTable` | `amazon_clean_rooms/models/memberships_idmappingtables_request_update_id_mapping_table.py` |
| `MembershipsIdmappingtablesRequestUpdateIdMappingTableDict` | `amazon_clean_rooms/models/memberships_idmappingtables_request_update_id_mapping_table.py` |
| `UpdateIdMappingTableOutput` | `amazon_clean_rooms/models/update_id_mapping_table_output.py` |
| `UpdateIdMappingTableErrorBody` | `amazon_clean_rooms/errors/update_id_mapping_table_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

