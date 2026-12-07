<!-- Generated file — do not edit; regenerated with the SDK. -->

# Configuredtableassociations — operations

Accessor: `client.configuredtableassociations` · Source: `amazon_clean_rooms/apis/configuredtableassociations.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.configuredtableassociations.create_configured_table_association

- **Route**: `POST /memberships/{membershipIdentifier}/configuredTableAssociations`
- **Auth**: `sigv4`
- **Signature**: `def create_configured_table_association(membership_identifier: str, *, body: MembershipsConfiguredTableAssociationsRequest | MembershipsConfiguredTableAssociationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateConfiguredTableAssociationOutput`
- **Returns (raw)**: `ApiResult[CreateConfiguredTableAssociationOutput, CreateConfiguredTableAssociationErrorBody]`
- **Error**: `CreateConfiguredTableAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MembershipsConfiguredTableAssociationsRequest` | `amazon_clean_rooms/models/memberships_configured_table_associations_request.py` |
| `MembershipsConfiguredTableAssociationsRequestDict` | `amazon_clean_rooms/models/memberships_configured_table_associations_request.py` |
| `CreateConfiguredTableAssociationOutput` | `amazon_clean_rooms/models/create_configured_table_association_output.py` |
| `CreateConfiguredTableAssociationErrorBody` | `amazon_clean_rooms/errors/create_configured_table_association_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_clean_rooms/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_clean_rooms/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.configuredtableassociations.delete_configured_table_association

- **Route**: `DELETE /memberships/{membershipIdentifier}/configuredTableAssociations/{configuredTableAssociationIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def delete_configured_table_association(configured_table_association_identifier: str, membership_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `configured_table_association_identifier`, `membership_identifier`
- **Params**: `configured_table_association_identifier` — path `configuredTableAssociationIdentifier` · `membership_identifier` — path `membershipIdentifier`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteConfiguredTableAssociationErrorBody]`
- **Error**: `DeleteConfiguredTableAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteConfiguredTableAssociationErrorBody` | `amazon_clean_rooms/errors/delete_configured_table_association_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_clean_rooms/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.configuredtableassociations.get_configured_table_association

- **Route**: `GET /memberships/{membershipIdentifier}/configuredTableAssociations/{configuredTableAssociationIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_configured_table_association(configured_table_association_identifier: str, membership_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `configured_table_association_identifier`, `membership_identifier`
- **Params**: `configured_table_association_identifier` — path `configuredTableAssociationIdentifier` · `membership_identifier` — path `membershipIdentifier`
- **Returns (parsed)**: `GetConfiguredTableAssociationOutput`
- **Returns (raw)**: `ApiResult[GetConfiguredTableAssociationOutput, GetConfiguredTableAssociationErrorBody]`
- **Error**: `GetConfiguredTableAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetConfiguredTableAssociationOutput` | `amazon_clean_rooms/models/get_configured_table_association_output.py` |
| `GetConfiguredTableAssociationErrorBody` | `amazon_clean_rooms/errors/get_configured_table_association_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.configuredtableassociations.list_configured_table_associations

- **Route**: `GET /memberships/{membershipIdentifier}/configuredTableAssociations`
- **Auth**: `sigv4`
- **Signature**: `def list_configured_table_associations(membership_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListConfiguredTableAssociationsOutput`
- **Returns (raw)**: `ApiResult[ListConfiguredTableAssociationsOutput, ListConfiguredTableAssociationsErrorBody]`
- **Error**: `ListConfiguredTableAssociationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListConfiguredTableAssociationsOutput` | `amazon_clean_rooms/models/list_configured_table_associations_output.py` |
| `ListConfiguredTableAssociationsErrorBody` | `amazon_clean_rooms/errors/list_configured_table_associations_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.configuredtableassociations.update_configured_table_association

- **Route**: `PATCH /memberships/{membershipIdentifier}/configuredTableAssociations/{configuredTableAssociationIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def update_configured_table_association(configured_table_association_identifier: str, membership_identifier: str, *, body: MembershipsConfiguredTableAssociationsRequestUpdateConfiguredTableAssociation | MembershipsConfiguredTableAssociationsRequestUpdateConfiguredTableAssociationDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `configured_table_association_identifier`, `membership_identifier`
- **Params**: `configured_table_association_identifier` — path `configuredTableAssociationIdentifier` · `membership_identifier` — path `membershipIdentifier` · `body` — JSON body
- **Returns (parsed)**: `UpdateConfiguredTableAssociationOutput`
- **Returns (raw)**: `ApiResult[UpdateConfiguredTableAssociationOutput, UpdateConfiguredTableAssociationErrorBody]`
- **Error**: `UpdateConfiguredTableAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MembershipsConfiguredTableAssociationsRequestUpdateConfiguredTableAssociation` | `amazon_clean_rooms/models/memberships_configured_table_associations_request_update_configured_table_association.py` |
| `MembershipsConfiguredTableAssociationsRequestUpdateConfiguredTableAssociationDict` | `amazon_clean_rooms/models/memberships_configured_table_associations_request_update_configured_table_association.py` |
| `UpdateConfiguredTableAssociationOutput` | `amazon_clean_rooms/models/update_configured_table_association_output.py` |
| `UpdateConfiguredTableAssociationErrorBody` | `amazon_clean_rooms/errors/update_configured_table_association_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_clean_rooms/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

