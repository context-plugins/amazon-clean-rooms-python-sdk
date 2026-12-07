<!-- Generated file — do not edit; regenerated with the SDK. -->

# Idnamespaceassociations — operations

Accessor: `client.idnamespaceassociations` · Source: `amazon_clean_rooms/apis/idnamespaceassociations.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.idnamespaceassociations.create_id_namespace_association

- **Route**: `POST /memberships/{membershipIdentifier}/idnamespaceassociations`
- **Auth**: `sigv4`
- **Signature**: `def create_id_namespace_association(membership_identifier: str, *, body: MembershipsIdnamespaceassociationsRequest | MembershipsIdnamespaceassociationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateIdNamespaceAssociationOutput`
- **Returns (raw)**: `ApiResult[CreateIdNamespaceAssociationOutput, CreateIdNamespaceAssociationErrorBody]`
- **Error**: `CreateIdNamespaceAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MembershipsIdnamespaceassociationsRequest` | `amazon_clean_rooms/models/memberships_idnamespaceassociations_request.py` |
| `MembershipsIdnamespaceassociationsRequestDict` | `amazon_clean_rooms/models/memberships_idnamespaceassociations_request.py` |
| `CreateIdNamespaceAssociationOutput` | `amazon_clean_rooms/models/create_id_namespace_association_output.py` |
| `CreateIdNamespaceAssociationErrorBody` | `amazon_clean_rooms/errors/create_id_namespace_association_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_clean_rooms/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_clean_rooms/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.idnamespaceassociations.delete_id_namespace_association

- **Route**: `DELETE /memberships/{membershipIdentifier}/idnamespaceassociations/{idNamespaceAssociationIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def delete_id_namespace_association(id_namespace_association_identifier: str, membership_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_namespace_association_identifier`, `membership_identifier`
- **Params**: `id_namespace_association_identifier` — path `idNamespaceAssociationIdentifier` · `membership_identifier` — path `membershipIdentifier`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteIdNamespaceAssociationErrorBody]`
- **Error**: `DeleteIdNamespaceAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteIdNamespaceAssociationErrorBody` | `amazon_clean_rooms/errors/delete_id_namespace_association_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.idnamespaceassociations.get_collaboration_id_namespace_association

- **Route**: `GET /collaborations/{collaborationIdentifier}/idnamespaceassociations/{idNamespaceAssociationIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_collaboration_id_namespace_association(collaboration_identifier: str, id_namespace_association_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `collaboration_identifier`, `id_namespace_association_identifier`
- **Params**: `collaboration_identifier` — path `collaborationIdentifier` · `id_namespace_association_identifier` — path `idNamespaceAssociationIdentifier`
- **Returns (parsed)**: `GetCollaborationIdNamespaceAssociationOutput`
- **Returns (raw)**: `ApiResult[GetCollaborationIdNamespaceAssociationOutput, GetCollaborationIdNamespaceAssociationErrorBody]`
- **Error**: `GetCollaborationIdNamespaceAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCollaborationIdNamespaceAssociationOutput` | `amazon_clean_rooms/models/get_collaboration_id_namespace_association_output.py` |
| `GetCollaborationIdNamespaceAssociationErrorBody` | `amazon_clean_rooms/errors/get_collaboration_id_namespace_association_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.idnamespaceassociations.get_id_namespace_association

- **Route**: `GET /memberships/{membershipIdentifier}/idnamespaceassociations/{idNamespaceAssociationIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_id_namespace_association(id_namespace_association_identifier: str, membership_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_namespace_association_identifier`, `membership_identifier`
- **Params**: `id_namespace_association_identifier` — path `idNamespaceAssociationIdentifier` · `membership_identifier` — path `membershipIdentifier`
- **Returns (parsed)**: `GetIdNamespaceAssociationOutput`
- **Returns (raw)**: `ApiResult[GetIdNamespaceAssociationOutput, GetIdNamespaceAssociationErrorBody]`
- **Error**: `GetIdNamespaceAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetIdNamespaceAssociationOutput` | `amazon_clean_rooms/models/get_id_namespace_association_output.py` |
| `GetIdNamespaceAssociationErrorBody` | `amazon_clean_rooms/errors/get_id_namespace_association_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.idnamespaceassociations.list_collaboration_id_namespace_associations

- **Route**: `GET /collaborations/{collaborationIdentifier}/idnamespaceassociations`
- **Auth**: `sigv4`
- **Signature**: `def list_collaboration_id_namespace_associations(collaboration_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `collaboration_identifier`
- **Params**: `collaboration_identifier` — path `collaborationIdentifier` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListCollaborationIdNamespaceAssociationsOutput`
- **Returns (raw)**: `ApiResult[ListCollaborationIdNamespaceAssociationsOutput, ListCollaborationIdNamespaceAssociationsErrorBody]`
- **Error**: `ListCollaborationIdNamespaceAssociationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListCollaborationIdNamespaceAssociationsOutput` | `amazon_clean_rooms/models/list_collaboration_id_namespace_associations_output.py` |
| `ListCollaborationIdNamespaceAssociationsErrorBody` | `amazon_clean_rooms/errors/list_collaboration_id_namespace_associations_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.idnamespaceassociations.list_id_namespace_associations

- **Route**: `GET /memberships/{membershipIdentifier}/idnamespaceassociations`
- **Auth**: `sigv4`
- **Signature**: `def list_id_namespace_associations(membership_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListIdNamespaceAssociationsOutput`
- **Returns (raw)**: `ApiResult[ListIdNamespaceAssociationsOutput, ListIdNamespaceAssociationsErrorBody]`
- **Error**: `ListIdNamespaceAssociationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListIdNamespaceAssociationsOutput` | `amazon_clean_rooms/models/list_id_namespace_associations_output.py` |
| `ListIdNamespaceAssociationsErrorBody` | `amazon_clean_rooms/errors/list_id_namespace_associations_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.idnamespaceassociations.update_id_namespace_association

- **Route**: `PATCH /memberships/{membershipIdentifier}/idnamespaceassociations/{idNamespaceAssociationIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def update_id_namespace_association(id_namespace_association_identifier: str, membership_identifier: str, *, body: MembershipsIdnamespaceassociationsRequestUpdateIdNamespaceAssociation | MembershipsIdnamespaceassociationsRequestUpdateIdNamespaceAssociationDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_namespace_association_identifier`, `membership_identifier`
- **Params**: `id_namespace_association_identifier` — path `idNamespaceAssociationIdentifier` · `membership_identifier` — path `membershipIdentifier` · `body` — JSON body
- **Returns (parsed)**: `UpdateIdNamespaceAssociationOutput`
- **Returns (raw)**: `ApiResult[UpdateIdNamespaceAssociationOutput, UpdateIdNamespaceAssociationErrorBody]`
- **Error**: `UpdateIdNamespaceAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MembershipsIdnamespaceassociationsRequestUpdateIdNamespaceAssociation` | `amazon_clean_rooms/models/memberships_idnamespaceassociations_request_update_id_namespace_association.py` |
| `MembershipsIdnamespaceassociationsRequestUpdateIdNamespaceAssociationDict` | `amazon_clean_rooms/models/memberships_idnamespaceassociations_request_update_id_namespace_association.py` |
| `UpdateIdNamespaceAssociationOutput` | `amazon_clean_rooms/models/update_id_namespace_association_output.py` |
| `UpdateIdNamespaceAssociationErrorBody` | `amazon_clean_rooms/errors/update_id_namespace_association_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

