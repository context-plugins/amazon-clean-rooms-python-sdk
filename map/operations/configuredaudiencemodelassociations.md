<!-- Generated file — do not edit; regenerated with the SDK. -->

# Configuredaudiencemodelassociations — operations

Accessor: `client.configuredaudiencemodelassociations` · Source: `amazon_clean_rooms/apis/configuredaudiencemodelassociations.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.configuredaudiencemodelassociations.create_configured_audience_model_association

- **Route**: `POST /memberships/{membershipIdentifier}/configuredaudiencemodelassociations`
- **Auth**: `sigv4`
- **Signature**: `def create_configured_audience_model_association(membership_identifier: str, *, body: MembershipsConfiguredaudiencemodelassociationsRequest | MembershipsConfiguredaudiencemodelassociationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateConfiguredAudienceModelAssociationOutput`
- **Returns (raw)**: `ApiResult[CreateConfiguredAudienceModelAssociationOutput, CreateConfiguredAudienceModelAssociationErrorBody]`
- **Error**: `CreateConfiguredAudienceModelAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MembershipsConfiguredaudiencemodelassociationsRequest` | `amazon_clean_rooms/models/memberships_configuredaudiencemodelassociations_request.py` |
| `MembershipsConfiguredaudiencemodelassociationsRequestDict` | `amazon_clean_rooms/models/memberships_configuredaudiencemodelassociations_request.py` |
| `CreateConfiguredAudienceModelAssociationOutput` | `amazon_clean_rooms/models/create_configured_audience_model_association_output.py` |
| `CreateConfiguredAudienceModelAssociationErrorBody` | `amazon_clean_rooms/errors/create_configured_audience_model_association_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_clean_rooms/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_clean_rooms/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.configuredaudiencemodelassociations.delete_configured_audience_model_association

- **Route**: `DELETE /memberships/{membershipIdentifier}/configuredaudiencemodelassociations/{configuredAudienceModelAssociationIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def delete_configured_audience_model_association(configured_audience_model_association_identifier: str, membership_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `configured_audience_model_association_identifier`, `membership_identifier`
- **Params**: `configured_audience_model_association_identifier` — path `configuredAudienceModelAssociationIdentifier` · `membership_identifier` — path `membershipIdentifier`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteConfiguredAudienceModelAssociationErrorBody]`
- **Error**: `DeleteConfiguredAudienceModelAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteConfiguredAudienceModelAssociationErrorBody` | `amazon_clean_rooms/errors/delete_configured_audience_model_association_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.configuredaudiencemodelassociations.get_collaboration_configured_audience_model_association

- **Route**: `GET /collaborations/{collaborationIdentifier}/configuredaudiencemodelassociations/{configuredAudienceModelAssociationIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_collaboration_configured_audience_model_association(collaboration_identifier: str, configured_audience_model_association_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `collaboration_identifier`, `configured_audience_model_association_identifier`
- **Params**: `collaboration_identifier` — path `collaborationIdentifier` · `configured_audience_model_association_identifier` — path `configuredAudienceModelAssociationIdentifier`
- **Returns (parsed)**: `GetCollaborationConfiguredAudienceModelAssociationOutput`
- **Returns (raw)**: `ApiResult[GetCollaborationConfiguredAudienceModelAssociationOutput, GetCollaborationConfiguredAudienceModelAssociationErrorBody]`
- **Error**: `GetCollaborationConfiguredAudienceModelAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCollaborationConfiguredAudienceModelAssociationOutput` | `amazon_clean_rooms/models/get_collaboration_configured_audience_model_association_output.py` |
| `GetCollaborationConfiguredAudienceModelAssociationErrorBody` | `amazon_clean_rooms/errors/get_collaboration_configured_audience_model_association_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.configuredaudiencemodelassociations.get_configured_audience_model_association

- **Route**: `GET /memberships/{membershipIdentifier}/configuredaudiencemodelassociations/{configuredAudienceModelAssociationIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_configured_audience_model_association(configured_audience_model_association_identifier: str, membership_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `configured_audience_model_association_identifier`, `membership_identifier`
- **Params**: `configured_audience_model_association_identifier` — path `configuredAudienceModelAssociationIdentifier` · `membership_identifier` — path `membershipIdentifier`
- **Returns (parsed)**: `GetConfiguredAudienceModelAssociationOutput`
- **Returns (raw)**: `ApiResult[GetConfiguredAudienceModelAssociationOutput, GetConfiguredAudienceModelAssociationErrorBody]`
- **Error**: `GetConfiguredAudienceModelAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetConfiguredAudienceModelAssociationOutput` | `amazon_clean_rooms/models/get_configured_audience_model_association_output.py` |
| `GetConfiguredAudienceModelAssociationErrorBody` | `amazon_clean_rooms/errors/get_configured_audience_model_association_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.configuredaudiencemodelassociations.list_collaboration_configured_audience_model_associations

- **Route**: `GET /collaborations/{collaborationIdentifier}/configuredaudiencemodelassociations`
- **Auth**: `sigv4`
- **Signature**: `def list_collaboration_configured_audience_model_associations(collaboration_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `collaboration_identifier`
- **Params**: `collaboration_identifier` — path `collaborationIdentifier` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListCollaborationConfiguredAudienceModelAssociationsOutput`
- **Returns (raw)**: `ApiResult[ListCollaborationConfiguredAudienceModelAssociationsOutput, ListCollaborationConfiguredAudienceModelAssociationsErrorBody]`
- **Error**: `ListCollaborationConfiguredAudienceModelAssociationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListCollaborationConfiguredAudienceModelAssociationsOutput` | `amazon_clean_rooms/models/list_collaboration_configured_audience_model_associations_output.py` |
| `ListCollaborationConfiguredAudienceModelAssociationsErrorBody` | `amazon_clean_rooms/errors/list_collaboration_configured_audience_model_associations_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.configuredaudiencemodelassociations.list_configured_audience_model_associations

- **Route**: `GET /memberships/{membershipIdentifier}/configuredaudiencemodelassociations`
- **Auth**: `sigv4`
- **Signature**: `def list_configured_audience_model_associations(membership_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `membership_identifier`
- **Params**: `membership_identifier` — path `membershipIdentifier` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListConfiguredAudienceModelAssociationsOutput`
- **Returns (raw)**: `ApiResult[ListConfiguredAudienceModelAssociationsOutput, ListConfiguredAudienceModelAssociationsErrorBody]`
- **Error**: `ListConfiguredAudienceModelAssociationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListConfiguredAudienceModelAssociationsOutput` | `amazon_clean_rooms/models/list_configured_audience_model_associations_output.py` |
| `ListConfiguredAudienceModelAssociationsErrorBody` | `amazon_clean_rooms/errors/list_configured_audience_model_associations_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

### client.configuredaudiencemodelassociations.update_configured_audience_model_association

- **Route**: `PATCH /memberships/{membershipIdentifier}/configuredaudiencemodelassociations/{configuredAudienceModelAssociationIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def update_configured_audience_model_association(configured_audience_model_association_identifier: str, membership_identifier: str, *, body: MembershipsConfiguredaudiencemodelassociationsRequestUpdateConfiguredAudienceModelAssociation | MembershipsConfiguredaudiencemodelassociationsRequestUpdateConfiguredAudienceModelAssociationDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `configured_audience_model_association_identifier`, `membership_identifier`
- **Params**: `configured_audience_model_association_identifier` — path `configuredAudienceModelAssociationIdentifier` · `membership_identifier` — path `membershipIdentifier` · `body` — JSON body
- **Returns (parsed)**: `UpdateConfiguredAudienceModelAssociationOutput`
- **Returns (raw)**: `ApiResult[UpdateConfiguredAudienceModelAssociationOutput, UpdateConfiguredAudienceModelAssociationErrorBody]`
- **Error**: `UpdateConfiguredAudienceModelAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MembershipsConfiguredaudiencemodelassociationsRequestUpdateConfiguredAudienceModelAssociation` | `amazon_clean_rooms/models/memberships_configuredaudiencemodelassociations_request_update_configured_audience_model_association.py` |
| `MembershipsConfiguredaudiencemodelassociationsRequestUpdateConfiguredAudienceModelAssociationDict` | `amazon_clean_rooms/models/memberships_configuredaudiencemodelassociations_request_update_configured_audience_model_association.py` |
| `UpdateConfiguredAudienceModelAssociationOutput` | `amazon_clean_rooms/models/update_configured_audience_model_association_output.py` |
| `UpdateConfiguredAudienceModelAssociationErrorBody` | `amazon_clean_rooms/errors/update_configured_audience_model_association_error.py` |
| `ValidationException` | `amazon_clean_rooms/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_clean_rooms/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_clean_rooms/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_clean_rooms/models/throttling_exception.py` |
| `InternalServerException` | `amazon_clean_rooms/models/internal_server_exception.py` |

