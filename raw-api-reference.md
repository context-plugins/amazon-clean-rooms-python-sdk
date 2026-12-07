# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonCleanRoomsClient](amazon_clean_rooms/client.py)

## Analysislogexports

> Source: [Analysislogexports](amazon_clean_rooms/apis/analysislogexports.py)

<details>
<summary><code>def get_analysis_log_export(membership_identifier: str, analysis_log_export_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetAnalysisLogExportOutput, GetAnalysisLogExportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about an analysis log export, including its current status and, if the export failed, the reason for the failure. Poll this operation until the status is SUCCESS or FAILED. An export can't be canceled after it starts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.analysislogexports.with_raw_response.get_analysis_log_export(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAnalysisLogExportOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAnalysisLogExportErrorBody
```

**Async**

```python
result = await async_client.analysislogexports.with_raw_response.get_analysis_log_export(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAnalysisLogExportOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAnalysisLogExportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | A unique identifier for the membership that the analysis log export belongs to. Currently accepts the membership ID. |
| <code>analysis_log_export_identifier</code> | <code>str</code> | The unique identifier of the analysis log export to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[GetAnalysisLogExportOutput](amazon_clean_rooms/models/get_analysis_log_export_output.py), [GetAnalysisLogExportErrorBody](amazon_clean_rooms/errors/get_analysis_log_export_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetAnalysisLogExportOutput](amazon_clean_rooms/models/get_analysis_log_export_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetAnalysisLogExportErrorBody](amazon_clean_rooms/errors/get_analysis_log_export_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_analysis_log_exports(membership_identifier: str, *, analysis_identifier: str | None = None, status: StatusListAnalysisLogExportsOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAnalysisLogExportsOutput, ListAnalysisLogExportsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists analysis log exports, sorted by the most recent export. Results are paginated. Use the nextToken parameter to retrieve additional results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.analysislogexports.with_raw_response.list_analysis_log_exports("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAnalysisLogExportsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAnalysisLogExportsErrorBody
```

**Async**

```python
result = await async_client.analysislogexports.with_raw_response.list_analysis_log_exports("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAnalysisLogExportsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAnalysisLogExportsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | A unique identifier for the membership to list analysis log exports for. Currently accepts the membership ID. |
| <code>analysis_identifier</code> | <code>str \| None</code> | A filter on the unique identifier of the protected query that the analysis logs were exported for.<br>**Default**: <code>None</code> |
| <code>status</code> | <code>[StatusListAnalysisLogExportsOrStr](amazon_clean_rooms/models/enums/status_list_analysis_log_exports.py) \| None</code> | A filter on the status of the analysis log export.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a nextToken even if the maxResults value has not been met.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[ListAnalysisLogExportsOutput](amazon_clean_rooms/models/list_analysis_log_exports_output.py), [ListAnalysisLogExportsErrorBody](amazon_clean_rooms/errors/list_analysis_log_exports_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAnalysisLogExportsOutput](amazon_clean_rooms/models/list_analysis_log_exports_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAnalysisLogExportsErrorBody](amazon_clean_rooms/errors/list_analysis_log_exports_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_analysis_log_export(membership_identifier: str, *, body: MembershipsAnalysislogexportsRequest | MembershipsAnalysislogexportsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartAnalysisLogExportOutput, StartAnalysisLogExportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts an export of the Apache Spark logs for a protected query to an Amazon S3 bucket that you own. Use the exported logs to diagnose a query that failed or that ran more slowly than you expected. Clean Rooms exports a redacted copy of the Spark logs instead of the raw logs. Analyze the exported logs with the tooling of your choice, such as Spark History Server. For details about what the exported logs contain, see https://docs.aws.amazon.com/clean-rooms/latest/userguide/export-analysis-logs-contents.html. The export runs asynchronously and returns with a status of IN_PROGRESS. Call GetAnalysisLogExport to poll for the final status. To use this operation, you must have the CAN_EXPORT_QUERY_ANALYSIS_LOG ability for your membership. You must also be the query runner or the query payer. Having the ability alone is not sufficient. The query must have reached a terminal state, and it must have reached the execution stage. A query that failed validation or that was canceled before it started produces no Spark logs. Log export isn't supported for queries that use differential privacy, and isn't supported for PySpark jobs. The destination bucket must be in the same Amazon Web Services Reg

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.analysislogexports.with_raw_response.start_analysis_log_export("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartAnalysisLogExportOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartAnalysisLogExportErrorBody
```

**Async**

```python
result = await async_client.analysislogexports.with_raw_response.start_analysis_log_export("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartAnalysisLogExportOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartAnalysisLogExportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | A unique identifier for the membership to export the analysis logs for. Currently accepts a membership ID. |
| <code>body</code> | <code>[MembershipsAnalysislogexportsRequest](amazon_clean_rooms/models/memberships_analysislogexports_request.py) \| [MembershipsAnalysislogexportsRequestDict](amazon_clean_rooms/models/memberships_analysislogexports_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[StartAnalysisLogExportOutput](amazon_clean_rooms/models/start_analysis_log_export_output.py), [StartAnalysisLogExportErrorBody](amazon_clean_rooms/errors/start_analysis_log_export_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartAnalysisLogExportOutput](amazon_clean_rooms/models/start_analysis_log_export_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartAnalysisLogExportErrorBody](amazon_clean_rooms/errors/start_analysis_log_export_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_clean_rooms/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AnalysisruleApi

> Source: [AnalysisruleApi](amazon_clean_rooms/apis/analysisrule_api.py)

<details>
<summary><code>def create_configured_table_analysis_rule(configured_table_identifier: str, *, body: ConfiguredTablesAnalysisRuleRequest | ConfiguredTablesAnalysisRuleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateConfiguredTableAnalysisRuleOutput, CreateConfiguredTableAnalysisRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new analysis rule for a configured table. Currently, only one analysis rule can be created for a given configured table.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.analysisrule_api.with_raw_response.create_configured_table_analysis_rule("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateConfiguredTableAnalysisRuleOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateConfiguredTableAnalysisRuleErrorBody
```

**Async**

```python
result = await async_client.analysisrule_api.with_raw_response.create_configured_table_analysis_rule(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateConfiguredTableAnalysisRuleOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateConfiguredTableAnalysisRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>configured_table_identifier</code> | <code>str</code> | The identifier for the configured table to create the analysis rule for. Currently accepts the configured table ID. |
| <code>body</code> | <code>[ConfiguredTablesAnalysisRuleRequest](amazon_clean_rooms/models/configured_tables_analysis_rule_request.py) \| [ConfiguredTablesAnalysisRuleRequestDict](amazon_clean_rooms/models/configured_tables_analysis_rule_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[CreateConfiguredTableAnalysisRuleOutput](amazon_clean_rooms/models/create_configured_table_analysis_rule_output.py), [CreateConfiguredTableAnalysisRuleErrorBody](amazon_clean_rooms/errors/create_configured_table_analysis_rule_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateConfiguredTableAnalysisRuleOutput](amazon_clean_rooms/models/create_configured_table_analysis_rule_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateConfiguredTableAnalysisRuleErrorBody](amazon_clean_rooms/errors/create_configured_table_analysis_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_clean_rooms/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_clean_rooms/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_configured_table_association_analysis_rule(membership_identifier: str, configured_table_association_identifier: str, *, body: MembershipsConfiguredTableAssociationsAnalysisRuleRequest | MembershipsConfiguredTableAssociationsAnalysisRuleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateConfiguredTableAssociationAnalysisRuleOutput, CreateConfiguredTableAssociationAnalysisRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new analysis rule for an associated configured table.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.analysisrule_api.with_raw_response.create_configured_table_association_analysis_rule(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateConfiguredTableAssociationAnalysisRuleOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateConfiguredTableAssociationAnalysisRuleErrorBody
```

**Async**

```python
result = await async_client.analysisrule_api.with_raw_response.create_configured_table_association_analysis_rule(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateConfiguredTableAssociationAnalysisRuleOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateConfiguredTableAssociationAnalysisRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | A unique identifier for the membership that the configured table association belongs to. Currently accepts the membership ID. |
| <code>configured_table_association_identifier</code> | <code>str</code> | The unique ID for the configured table association. Currently accepts the configured table association ID. |
| <code>body</code> | <code>[MembershipsConfiguredTableAssociationsAnalysisRuleRequest](amazon_clean_rooms/models/memberships_configured_table_associations_analysis_rule_request.py) \| [MembershipsConfiguredTableAssociationsAnalysisRuleRequestDict](amazon_clean_rooms/models/memberships_configured_table_associations_analysis_rule_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[CreateConfiguredTableAssociationAnalysisRuleOutput](amazon_clean_rooms/models/create_configured_table_association_analysis_rule_output.py), [CreateConfiguredTableAssociationAnalysisRuleErrorBody](amazon_clean_rooms/errors/create_configured_table_association_analysis_rule_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateConfiguredTableAssociationAnalysisRuleOutput](amazon_clean_rooms/models/create_configured_table_association_analysis_rule_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateConfiguredTableAssociationAnalysisRuleErrorBody](amazon_clean_rooms/errors/create_configured_table_association_analysis_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_clean_rooms/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_intermediate_table_analysis_rule(membership_identifier: str, intermediate_table_identifier: str, *, body: MembershipsIntermediateTablesAnalysisRuleRequest | MembershipsIntermediateTablesAnalysisRuleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateIntermediateTableAnalysisRuleOutput, CreateIntermediateTableAnalysisRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an analysis rule for an intermediate table. Only the CUSTOM analysis rule type is supported. Only the intermediate table owner can call this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.analysisrule_api.with_raw_response.create_intermediate_table_analysis_rule(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateIntermediateTableAnalysisRuleOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateIntermediateTableAnalysisRuleErrorBody
```

**Async**

```python
result = await async_client.analysisrule_api.with_raw_response.create_intermediate_table_analysis_rule(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateIntermediateTableAnalysisRuleOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateIntermediateTableAnalysisRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | The unique identifier of the membership that contains the intermediate table. |
| <code>intermediate_table_identifier</code> | <code>str</code> | The unique identifier of the intermediate table for which to create the analysis rule. |
| <code>body</code> | <code>[MembershipsIntermediateTablesAnalysisRuleRequest](amazon_clean_rooms/models/memberships_intermediate_tables_analysis_rule_request.py) \| [MembershipsIntermediateTablesAnalysisRuleRequestDict](amazon_clean_rooms/models/memberships_intermediate_tables_analysis_rule_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[CreateIntermediateTableAnalysisRuleOutput](amazon_clean_rooms/models/create_intermediate_table_analysis_rule_output.py), [CreateIntermediateTableAnalysisRuleErrorBody](amazon_clean_rooms/errors/create_intermediate_table_analysis_rule_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateIntermediateTableAnalysisRuleOutput](amazon_clean_rooms/models/create_intermediate_table_analysis_rule_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateIntermediateTableAnalysisRuleErrorBody](amazon_clean_rooms/errors/create_intermediate_table_analysis_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_clean_rooms/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_clean_rooms/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_configured_table_analysis_rule(configured_table_identifier: str, analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteConfiguredTableAnalysisRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a configured table analysis rule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.analysisrule_api.with_raw_response.delete_configured_table_analysis_rule(
    "some example string", AnalysisRuleTypeVariantUrhsjb.AGGREGATION
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConfiguredTableAnalysisRuleErrorBody
```

**Async**

```python
result = await async_client.analysisrule_api.with_raw_response.delete_configured_table_analysis_rule(
    "some example string", AnalysisRuleTypeVariantUrhsjb.AGGREGATION
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConfiguredTableAnalysisRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>configured_table_identifier</code> | <code>str</code> | The unique identifier for the configured table that the analysis rule applies to. Currently accepts the configured table ID. |
| <code>analysis_rule_type</code> | <code>[AnalysisRuleTypeVariantUrhsjbOrStr](amazon_clean_rooms/models/enums/analysis_rule_type_variant_urhsjb.py)</code> | The analysis rule type to be deleted. Configured table analysis rules are uniquely identified by their configured table identifier and analysis rule type. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteConfiguredTableAnalysisRuleErrorBody](amazon_clean_rooms/errors/delete_configured_table_analysis_rule_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteConfiguredTableAnalysisRuleErrorBody](amazon_clean_rooms/errors/delete_configured_table_analysis_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_clean_rooms/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_configured_table_association_analysis_rule(membership_identifier: str, configured_table_association_identifier: str, analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteConfiguredTableAssociationAnalysisRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an analysis rule for a configured table association.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.analysisrule_api.with_raw_response.delete_configured_table_association_analysis_rule(
    "some example string", "some example string", AnalysisRuleTypeVariantUrhsjb.AGGREGATION
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConfiguredTableAssociationAnalysisRuleErrorBody
```

**Async**

```python
result = await async_client.analysisrule_api.with_raw_response.delete_configured_table_association_analysis_rule(
    "some example string", "some example string", AnalysisRuleTypeVariantUrhsjb.AGGREGATION
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConfiguredTableAssociationAnalysisRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | A unique identifier for the membership that the configured table association belongs to. Currently accepts the membership ID. |
| <code>configured_table_association_identifier</code> | <code>str</code> | The identiﬁer for the conﬁgured table association that's related to the analysis rule that you want to delete. |
| <code>analysis_rule_type</code> | <code>[AnalysisRuleTypeVariantUrhsjbOrStr](amazon_clean_rooms/models/enums/analysis_rule_type_variant_urhsjb.py)</code> | The type of the analysis rule that you want to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteConfiguredTableAssociationAnalysisRuleErrorBody](amazon_clean_rooms/errors/delete_configured_table_association_analysis_rule_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteConfiguredTableAssociationAnalysisRuleErrorBody](amazon_clean_rooms/errors/delete_configured_table_association_analysis_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_clean_rooms/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_intermediate_table_analysis_rule(membership_identifier: str, intermediate_table_identifier: str, analysis_rule_type: AnalysisRuleTypeWithoutAggregationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteIntermediateTableAnalysisRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an analysis rule from an intermediate table. After the analysis rule is deleted, the intermediate table becomes unqueryable until a new analysis rule is attached. Only the intermediate table owner can call this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.analysisrule_api.with_raw_response.delete_intermediate_table_analysis_rule(
    "some example string", "some example string", AnalysisRuleTypeWithoutAggregation.CUSTOM
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIntermediateTableAnalysisRuleErrorBody
```

**Async**

```python
result = await async_client.analysisrule_api.with_raw_response.delete_intermediate_table_analysis_rule(
    "some example string", "some example string", AnalysisRuleTypeWithoutAggregation.CUSTOM
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIntermediateTableAnalysisRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | The unique identifier of the membership that contains the intermediate table. |
| <code>intermediate_table_identifier</code> | <code>str</code> | The unique identifier of the intermediate table from which to delete the analysis rule. |
| <code>analysis_rule_type</code> | <code>[AnalysisRuleTypeWithoutAggregationOrStr](amazon_clean_rooms/models/enums/analysis_rule_type_without_aggregation.py)</code> | The type of analysis rule to delete. Currently, only CUSTOM is supported. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteIntermediateTableAnalysisRuleErrorBody](amazon_clean_rooms/errors/delete_intermediate_table_analysis_rule_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteIntermediateTableAnalysisRuleErrorBody](amazon_clean_rooms/errors/delete_intermediate_table_analysis_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_clean_rooms/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_configured_table_analysis_rule(configured_table_identifier: str, analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetConfiguredTableAnalysisRuleOutput, GetConfiguredTableAnalysisRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a configured table analysis rule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.analysisrule_api.with_raw_response.get_configured_table_analysis_rule(
    "some example string", AnalysisRuleTypeVariantUrhsjb.AGGREGATION
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetConfiguredTableAnalysisRuleOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConfiguredTableAnalysisRuleErrorBody
```

**Async**

```python
result = await async_client.analysisrule_api.with_raw_response.get_configured_table_analysis_rule(
    "some example string", AnalysisRuleTypeVariantUrhsjb.AGGREGATION
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetConfiguredTableAnalysisRuleOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConfiguredTableAnalysisRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>configured_table_identifier</code> | <code>str</code> | The unique identifier for the configured table to retrieve. Currently accepts the configured table ID. |
| <code>analysis_rule_type</code> | <code>[AnalysisRuleTypeVariantUrhsjbOrStr](amazon_clean_rooms/models/enums/analysis_rule_type_variant_urhsjb.py)</code> | The analysis rule to be retrieved. Configured table analysis rules are uniquely identified by their configured table identifier and analysis rule type. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[GetConfiguredTableAnalysisRuleOutput](amazon_clean_rooms/models/get_configured_table_analysis_rule_output.py), [GetConfiguredTableAnalysisRuleErrorBody](amazon_clean_rooms/errors/get_configured_table_analysis_rule_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetConfiguredTableAnalysisRuleOutput](amazon_clean_rooms/models/get_configured_table_analysis_rule_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetConfiguredTableAnalysisRuleErrorBody](amazon_clean_rooms/errors/get_configured_table_analysis_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_configured_table_association_analysis_rule(membership_identifier: str, configured_table_association_identifier: str, analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetConfiguredTableAssociationAnalysisRuleOutput, GetConfiguredTableAssociationAnalysisRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the analysis rule for a configured table association.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.analysisrule_api.with_raw_response.get_configured_table_association_analysis_rule(
    "some example string", "some example string", AnalysisRuleTypeVariantUrhsjb.AGGREGATION
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetConfiguredTableAssociationAnalysisRuleOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConfiguredTableAssociationAnalysisRuleErrorBody
```

**Async**

```python
result = await async_client.analysisrule_api.with_raw_response.get_configured_table_association_analysis_rule(
    "some example string", "some example string", AnalysisRuleTypeVariantUrhsjb.AGGREGATION
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetConfiguredTableAssociationAnalysisRuleOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConfiguredTableAssociationAnalysisRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | A unique identifier for the membership that the configured table association belongs to. Currently accepts the membership ID. |
| <code>configured_table_association_identifier</code> | <code>str</code> | The identiﬁer for the conﬁgured table association that's related to the analysis rule. |
| <code>analysis_rule_type</code> | <code>[AnalysisRuleTypeVariantUrhsjbOrStr](amazon_clean_rooms/models/enums/analysis_rule_type_variant_urhsjb.py)</code> | The type of analysis rule that you want to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[GetConfiguredTableAssociationAnalysisRuleOutput](amazon_clean_rooms/models/get_configured_table_association_analysis_rule_output.py), [GetConfiguredTableAssociationAnalysisRuleErrorBody](amazon_clean_rooms/errors/get_configured_table_association_analysis_rule_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetConfiguredTableAssociationAnalysisRuleOutput](amazon_clean_rooms/models/get_configured_table_association_analysis_rule_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetConfiguredTableAssociationAnalysisRuleErrorBody](amazon_clean_rooms/errors/get_configured_table_association_analysis_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_intermediate_table_analysis_rule(membership_identifier: str, intermediate_table_identifier: str, analysis_rule_type: AnalysisRuleTypeWithoutAggregationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetIntermediateTableAnalysisRuleOutput, GetIntermediateTableAnalysisRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the analysis rule for an intermediate table.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.analysisrule_api.with_raw_response.get_intermediate_table_analysis_rule(
    "some example string", "some example string", AnalysisRuleTypeWithoutAggregation.CUSTOM
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetIntermediateTableAnalysisRuleOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIntermediateTableAnalysisRuleErrorBody
```

**Async**

```python
result = await async_client.analysisrule_api.with_raw_response.get_intermediate_table_analysis_rule(
    "some example string", "some example string", AnalysisRuleTypeWithoutAggregation.CUSTOM
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetIntermediateTableAnalysisRuleOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIntermediateTableAnalysisRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | The unique identifier of the membership that contains the intermediate table. |
| <code>intermediate_table_identifier</code> | <code>str</code> | The unique identifier of the intermediate table for which to retrieve the analysis rule. |
| <code>analysis_rule_type</code> | <code>[AnalysisRuleTypeWithoutAggregationOrStr](amazon_clean_rooms/models/enums/analysis_rule_type_without_aggregation.py)</code> | The type of analysis rule to retrieve. Currently, only CUSTOM is supported. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[GetIntermediateTableAnalysisRuleOutput](amazon_clean_rooms/models/get_intermediate_table_analysis_rule_output.py), [GetIntermediateTableAnalysisRuleErrorBody](amazon_clean_rooms/errors/get_intermediate_table_analysis_rule_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetIntermediateTableAnalysisRuleOutput](amazon_clean_rooms/models/get_intermediate_table_analysis_rule_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetIntermediateTableAnalysisRuleErrorBody](amazon_clean_rooms/errors/get_intermediate_table_analysis_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_schema_analysis_rule(collaboration_identifier: str, name: str, type_: TypeGetSchemaAnalysisRuleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetSchemaAnalysisRuleOutput, GetSchemaAnalysisRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a schema analysis rule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.analysisrule_api.with_raw_response.get_schema_analysis_rule(
    "some example string", "some example string", TypeGetSchemaAnalysisRule.AGGREGATION
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSchemaAnalysisRuleOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSchemaAnalysisRuleErrorBody
```

**Async**

```python
result = await async_client.analysisrule_api.with_raw_response.get_schema_analysis_rule(
    "some example string", "some example string", TypeGetSchemaAnalysisRule.AGGREGATION
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSchemaAnalysisRuleOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSchemaAnalysisRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>collaboration_identifier</code> | <code>str</code> | A unique identifier for the collaboration that the schema belongs to. Currently accepts a collaboration ID. |
| <code>name</code> | <code>str</code> | The name of the schema to retrieve the analysis rule for. |
| <code>type_</code> | <code>[TypeGetSchemaAnalysisRuleOrStr](amazon_clean_rooms/models/enums/type_get_schema_analysis_rule.py)</code> | The type of the schema analysis rule to retrieve. Schema analysis rules are uniquely identified by a combination of the collaboration, the schema name, and their type. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[GetSchemaAnalysisRuleOutput](amazon_clean_rooms/models/get_schema_analysis_rule_output.py), [GetSchemaAnalysisRuleErrorBody](amazon_clean_rooms/errors/get_schema_analysis_rule_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetSchemaAnalysisRuleOutput](amazon_clean_rooms/models/get_schema_analysis_rule_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetSchemaAnalysisRuleErrorBody](amazon_clean_rooms/errors/get_schema_analysis_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_configured_table_analysis_rule(configured_table_identifier: str, analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr, *, body: ConfiguredTablesAnalysisRuleRequestUpdateConfiguredTableAnalysisRule | ConfiguredTablesAnalysisRuleRequestUpdateConfiguredTableAnalysisRuleDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateConfiguredTableAnalysisRuleOutput, UpdateConfiguredTableAnalysisRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a configured table analysis rule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.analysisrule_api.with_raw_response.update_configured_table_analysis_rule(
    "some example string", AnalysisRuleTypeVariantUrhsjb.AGGREGATION
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateConfiguredTableAnalysisRuleOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConfiguredTableAnalysisRuleErrorBody
```

**Async**

```python
result = await async_client.analysisrule_api.with_raw_response.update_configured_table_analysis_rule(
    "some example string", AnalysisRuleTypeVariantUrhsjb.AGGREGATION
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateConfiguredTableAnalysisRuleOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConfiguredTableAnalysisRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>configured_table_identifier</code> | <code>str</code> | The unique identifier for the configured table that the analysis rule applies to. Currently accepts the configured table ID. |
| <code>analysis_rule_type</code> | <code>[AnalysisRuleTypeVariantUrhsjbOrStr](amazon_clean_rooms/models/enums/analysis_rule_type_variant_urhsjb.py)</code> | The analysis rule type to be updated. Configured table analysis rules are uniquely identified by their configured table identifier and analysis rule type. |
| <code>body</code> | <code>[ConfiguredTablesAnalysisRuleRequestUpdateConfiguredTableAnalysisRule](amazon_clean_rooms/models/configured_tables_analysis_rule_request_update_configured_table_analysis_rule.py) \| [ConfiguredTablesAnalysisRuleRequestUpdateConfiguredTableAnalysisRuleDict](amazon_clean_rooms/models/configured_tables_analysis_rule_request_update_configured_table_analysis_rule.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[UpdateConfiguredTableAnalysisRuleOutput](amazon_clean_rooms/models/update_configured_table_analysis_rule_output.py), [UpdateConfiguredTableAnalysisRuleErrorBody](amazon_clean_rooms/errors/update_configured_table_analysis_rule_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateConfiguredTableAnalysisRuleOutput](amazon_clean_rooms/models/update_configured_table_analysis_rule_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateConfiguredTableAnalysisRuleErrorBody](amazon_clean_rooms/errors/update_configured_table_analysis_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_clean_rooms/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_clean_rooms/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_configured_table_association_analysis_rule(membership_identifier: str, configured_table_association_identifier: str, analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr, *, body: MembershipsConfiguredTableAssociationsAnalysisRuleAnalysisRuleTypeRequest | MembershipsConfiguredTableAssociationsAnalysisRuleAnalysisRuleTypeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateConfiguredTableAssociationAnalysisRuleOutput, UpdateConfiguredTableAssociationAnalysisRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the analysis rule for a configured table association.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.analysisrule_api.with_raw_response.update_configured_table_association_analysis_rule(
    "some example string", "some example string", AnalysisRuleTypeVariantUrhsjb.AGGREGATION
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateConfiguredTableAssociationAnalysisRuleOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConfiguredTableAssociationAnalysisRuleErrorBody
```

**Async**

```python
result = await async_client.analysisrule_api.with_raw_response.update_configured_table_association_analysis_rule(
    "some example string", "some example string", AnalysisRuleTypeVariantUrhsjb.AGGREGATION
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateConfiguredTableAssociationAnalysisRuleOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConfiguredTableAssociationAnalysisRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | A unique identifier for the membership that the configured table association belongs to. Currently accepts the membership ID. |
| <code>configured_table_association_identifier</code> | <code>str</code> | The identifier for the configured table association to update. |
| <code>analysis_rule_type</code> | <code>[AnalysisRuleTypeVariantUrhsjbOrStr](amazon_clean_rooms/models/enums/analysis_rule_type_variant_urhsjb.py)</code> | The analysis rule type that you want to update. |
| <code>body</code> | <code>[MembershipsConfiguredTableAssociationsAnalysisRuleAnalysisRuleTypeRequest](amazon_clean_rooms/models/memberships_configured_table_associations_analysis_rule_analysis_rule_type_request.py) \| [MembershipsConfiguredTableAssociationsAnalysisRuleAnalysisRuleTypeRequestDict](amazon_clean_rooms/models/memberships_configured_table_associations_analysis_rule_analysis_rule_type_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[UpdateConfiguredTableAssociationAnalysisRuleOutput](amazon_clean_rooms/models/update_configured_table_association_analysis_rule_output.py), [UpdateConfiguredTableAssociationAnalysisRuleErrorBody](amazon_clean_rooms/errors/update_configured_table_association_analysis_rule_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateConfiguredTableAssociationAnalysisRuleOutput](amazon_clean_rooms/models/update_configured_table_association_analysis_rule_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateConfiguredTableAssociationAnalysisRuleErrorBody](amazon_clean_rooms/errors/update_configured_table_association_analysis_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_clean_rooms/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_intermediate_table_analysis_rule(membership_identifier: str, intermediate_table_identifier: str, analysis_rule_type: AnalysisRuleTypeWithoutAggregationOrStr, *, body: MembershipsIntermediateTablesAnalysisRuleAnalysisRuleTypeRequest | MembershipsIntermediateTablesAnalysisRuleAnalysisRuleTypeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateIntermediateTableAnalysisRuleOutput, UpdateIntermediateTableAnalysisRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the analysis rule policy for an intermediate table. Only the intermediate table owner can call this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.analysisrule_api.with_raw_response.update_intermediate_table_analysis_rule(
    "some example string", "some example string", AnalysisRuleTypeWithoutAggregation.CUSTOM
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateIntermediateTableAnalysisRuleOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateIntermediateTableAnalysisRuleErrorBody
```

**Async**

```python
result = await async_client.analysisrule_api.with_raw_response.update_intermediate_table_analysis_rule(
    "some example string", "some example string", AnalysisRuleTypeWithoutAggregation.CUSTOM
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateIntermediateTableAnalysisRuleOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateIntermediateTableAnalysisRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | The unique identifier of the membership that contains the intermediate table. |
| <code>intermediate_table_identifier</code> | <code>str</code> | The unique identifier of the intermediate table for which to update the analysis rule. |
| <code>analysis_rule_type</code> | <code>[AnalysisRuleTypeWithoutAggregationOrStr](amazon_clean_rooms/models/enums/analysis_rule_type_without_aggregation.py)</code> | The type of analysis rule to update. Currently, only CUSTOM is supported. |
| <code>body</code> | <code>[MembershipsIntermediateTablesAnalysisRuleAnalysisRuleTypeRequest](amazon_clean_rooms/models/memberships_intermediate_tables_analysis_rule_analysis_rule_type_request.py) \| [MembershipsIntermediateTablesAnalysisRuleAnalysisRuleTypeRequestDict](amazon_clean_rooms/models/memberships_intermediate_tables_analysis_rule_analysis_rule_type_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[UpdateIntermediateTableAnalysisRuleOutput](amazon_clean_rooms/models/update_intermediate_table_analysis_rule_output.py), [UpdateIntermediateTableAnalysisRuleErrorBody](amazon_clean_rooms/errors/update_intermediate_table_analysis_rule_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateIntermediateTableAnalysisRuleOutput](amazon_clean_rooms/models/update_intermediate_table_analysis_rule_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateIntermediateTableAnalysisRuleErrorBody](amazon_clean_rooms/errors/update_intermediate_table_analysis_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_clean_rooms/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Analysistemplates

> Source: [Analysistemplates](amazon_clean_rooms/apis/analysistemplates.py)

<details>
<summary><code>def create_analysis_template(membership_identifier: str, *, body: MembershipsAnalysistemplatesRequest | MembershipsAnalysistemplatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateAnalysisTemplateOutput, CreateAnalysisTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new analysis template.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.analysistemplates.with_raw_response.create_analysis_template("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateAnalysisTemplateOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAnalysisTemplateErrorBody
```

**Async**

```python
result = await async_client.analysistemplates.with_raw_response.create_analysis_template("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateAnalysisTemplateOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAnalysisTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | The identifier for a membership resource. |
| <code>body</code> | <code>[MembershipsAnalysistemplatesRequest](amazon_clean_rooms/models/memberships_analysistemplates_request.py) \| [MembershipsAnalysistemplatesRequestDict](amazon_clean_rooms/models/memberships_analysistemplates_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[CreateAnalysisTemplateOutput](amazon_clean_rooms/models/create_analysis_template_output.py), [CreateAnalysisTemplateErrorBody](amazon_clean_rooms/errors/create_analysis_template_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateAnalysisTemplateOutput](amazon_clean_rooms/models/create_analysis_template_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateAnalysisTemplateErrorBody](amazon_clean_rooms/errors/create_analysis_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_clean_rooms/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_clean_rooms/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_analysis_template(membership_identifier: str, analysis_template_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteAnalysisTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an analysis template.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.analysistemplates.with_raw_response.delete_analysis_template(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAnalysisTemplateErrorBody
```

**Async**

```python
result = await async_client.analysistemplates.with_raw_response.delete_analysis_template(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAnalysisTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | The identifier for a membership resource. |
| <code>analysis_template_identifier</code> | <code>str</code> | The identifier for the analysis template resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteAnalysisTemplateErrorBody](amazon_clean_rooms/errors/delete_analysis_template_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteAnalysisTemplateErrorBody](amazon_clean_rooms/errors/delete_analysis_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_analysis_template(membership_identifier: str, analysis_template_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetAnalysisTemplateOutput, GetAnalysisTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves an analysis template.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.analysistemplates.with_raw_response.get_analysis_template("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAnalysisTemplateOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAnalysisTemplateErrorBody
```

**Async**

```python
result = await async_client.analysistemplates.with_raw_response.get_analysis_template(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAnalysisTemplateOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAnalysisTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | The identifier for a membership resource. |
| <code>analysis_template_identifier</code> | <code>str</code> | The identifier for the analysis template resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[GetAnalysisTemplateOutput](amazon_clean_rooms/models/get_analysis_template_output.py), [GetAnalysisTemplateErrorBody](amazon_clean_rooms/errors/get_analysis_template_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetAnalysisTemplateOutput](amazon_clean_rooms/models/get_analysis_template_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetAnalysisTemplateErrorBody](amazon_clean_rooms/errors/get_analysis_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_collaboration_analysis_template(collaboration_identifier: str, analysis_template_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetCollaborationAnalysisTemplateOutput, GetCollaborationAnalysisTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves an analysis template within a collaboration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.analysistemplates.with_raw_response.get_collaboration_analysis_template(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCollaborationAnalysisTemplateOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCollaborationAnalysisTemplateErrorBody
```

**Async**

```python
result = await async_client.analysistemplates.with_raw_response.get_collaboration_analysis_template(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCollaborationAnalysisTemplateOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCollaborationAnalysisTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>collaboration_identifier</code> | <code>str</code> | A unique identifier for the collaboration that the analysis templates belong to. Currently accepts collaboration ID. |
| <code>analysis_template_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) associated with the analysis template within a collaboration. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[GetCollaborationAnalysisTemplateOutput](amazon_clean_rooms/models/get_collaboration_analysis_template_output.py), [GetCollaborationAnalysisTemplateErrorBody](amazon_clean_rooms/errors/get_collaboration_analysis_template_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetCollaborationAnalysisTemplateOutput](amazon_clean_rooms/models/get_collaboration_analysis_template_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetCollaborationAnalysisTemplateErrorBody](amazon_clean_rooms/errors/get_collaboration_analysis_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_analysis_templates(membership_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAnalysisTemplatesOutput, ListAnalysisTemplatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists analysis templates that the caller owns.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.analysistemplates.with_raw_response.list_analysis_templates("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAnalysisTemplatesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAnalysisTemplatesErrorBody
```

**Async**

```python
result = await async_client.analysistemplates.with_raw_response.list_analysis_templates("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAnalysisTemplatesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAnalysisTemplatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | The identifier for a membership resource. |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a `nextToken` even if the `maxResults` value has not been met.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[ListAnalysisTemplatesOutput](amazon_clean_rooms/models/list_analysis_templates_output.py), [ListAnalysisTemplatesErrorBody](amazon_clean_rooms/errors/list_analysis_templates_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAnalysisTemplatesOutput](amazon_clean_rooms/models/list_analysis_templates_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAnalysisTemplatesErrorBody](amazon_clean_rooms/errors/list_analysis_templates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_collaboration_analysis_templates(collaboration_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCollaborationAnalysisTemplatesOutput, ListCollaborationAnalysisTemplatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists analysis templates within a collaboration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.analysistemplates.with_raw_response.list_collaboration_analysis_templates("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCollaborationAnalysisTemplatesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCollaborationAnalysisTemplatesErrorBody
```

**Async**

```python
result = await async_client.analysistemplates.with_raw_response.list_collaboration_analysis_templates(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCollaborationAnalysisTemplatesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCollaborationAnalysisTemplatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>collaboration_identifier</code> | <code>str</code> | A unique identifier for the collaboration that the analysis templates belong to. Currently accepts collaboration ID. |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a `nextToken` even if the `maxResults` value has not been met.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[ListCollaborationAnalysisTemplatesOutput](amazon_clean_rooms/models/list_collaboration_analysis_templates_output.py), [ListCollaborationAnalysisTemplatesErrorBody](amazon_clean_rooms/errors/list_collaboration_analysis_templates_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCollaborationAnalysisTemplatesOutput](amazon_clean_rooms/models/list_collaboration_analysis_templates_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListCollaborationAnalysisTemplatesErrorBody](amazon_clean_rooms/errors/list_collaboration_analysis_templates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_analysis_template(membership_identifier: str, analysis_template_identifier: str, *, body: MembershipsAnalysistemplatesRequestUpdateAnalysisTemplate | MembershipsAnalysistemplatesRequestUpdateAnalysisTemplateDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateAnalysisTemplateOutput, UpdateAnalysisTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the analysis template metadata.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.analysistemplates.with_raw_response.update_analysis_template(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateAnalysisTemplateOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAnalysisTemplateErrorBody
```

**Async**

```python
result = await async_client.analysistemplates.with_raw_response.update_analysis_template(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateAnalysisTemplateOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAnalysisTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | The identifier for a membership resource. |
| <code>analysis_template_identifier</code> | <code>str</code> | The identifier for the analysis template resource. |
| <code>body</code> | <code>[MembershipsAnalysistemplatesRequestUpdateAnalysisTemplate](amazon_clean_rooms/models/memberships_analysistemplates_request_update_analysis_template.py) \| [MembershipsAnalysistemplatesRequestUpdateAnalysisTemplateDict](amazon_clean_rooms/models/memberships_analysistemplates_request_update_analysis_template.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[UpdateAnalysisTemplateOutput](amazon_clean_rooms/models/update_analysis_template_output.py), [UpdateAnalysisTemplateErrorBody](amazon_clean_rooms/errors/update_analysis_template_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateAnalysisTemplateOutput](amazon_clean_rooms/models/update_analysis_template_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateAnalysisTemplateErrorBody](amazon_clean_rooms/errors/update_analysis_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Changerequests

> Source: [Changerequests](amazon_clean_rooms/apis/changerequests.py)

<details>
<summary><code>def create_collaboration_change_request(collaboration_identifier: str, *, body: CollaborationsChangeRequestsRequest | CollaborationsChangeRequestsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateCollaborationChangeRequestOutput, CreateCollaborationChangeRequestErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new change request to modify an existing collaboration. This enables post-creation modifications to collaborations through a structured API-driven approach.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.changerequests.with_raw_response.create_collaboration_change_request("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateCollaborationChangeRequestOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCollaborationChangeRequestErrorBody
```

**Async**

```python
result = await async_client.changerequests.with_raw_response.create_collaboration_change_request("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateCollaborationChangeRequestOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCollaborationChangeRequestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>collaboration_identifier</code> | <code>str</code> | The identifier of the collaboration that the change request is made against. |
| <code>body</code> | <code>[CollaborationsChangeRequestsRequest](amazon_clean_rooms/models/collaborations_change_requests_request.py) \| [CollaborationsChangeRequestsRequestDict](amazon_clean_rooms/models/collaborations_change_requests_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[CreateCollaborationChangeRequestOutput](amazon_clean_rooms/models/create_collaboration_change_request_output.py), [CreateCollaborationChangeRequestErrorBody](amazon_clean_rooms/errors/create_collaboration_change_request_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateCollaborationChangeRequestOutput](amazon_clean_rooms/models/create_collaboration_change_request_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateCollaborationChangeRequestErrorBody](amazon_clean_rooms/errors/create_collaboration_change_request_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_clean_rooms/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_clean_rooms/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_collaboration_change_request(collaboration_identifier: str, change_request_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetCollaborationChangeRequestOutput, GetCollaborationChangeRequestErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves detailed information about a specific collaboration change request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.changerequests.with_raw_response.get_collaboration_change_request(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCollaborationChangeRequestOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCollaborationChangeRequestErrorBody
```

**Async**

```python
result = await async_client.changerequests.with_raw_response.get_collaboration_change_request(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCollaborationChangeRequestOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCollaborationChangeRequestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>collaboration_identifier</code> | <code>str</code> | The identifier of the collaboration that the change request is made against. |
| <code>change_request_identifier</code> | <code>str</code> | A unique identifier for the change request to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[GetCollaborationChangeRequestOutput](amazon_clean_rooms/models/get_collaboration_change_request_output.py), [GetCollaborationChangeRequestErrorBody](amazon_clean_rooms/errors/get_collaboration_change_request_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetCollaborationChangeRequestOutput](amazon_clean_rooms/models/get_collaboration_change_request_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetCollaborationChangeRequestErrorBody](amazon_clean_rooms/errors/get_collaboration_change_request_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_collaboration_change_requests(collaboration_identifier: str, *, status: StatusListCollaborationChangeRequestsOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCollaborationChangeRequestsOutput, ListCollaborationChangeRequestsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all change requests for a collaboration with pagination support. Returns change requests sorted by creation time.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.changerequests.with_raw_response.list_collaboration_change_requests("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCollaborationChangeRequestsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCollaborationChangeRequestsErrorBody
```

**Async**

```python
result = await async_client.changerequests.with_raw_response.list_collaboration_change_requests("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCollaborationChangeRequestsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCollaborationChangeRequestsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>collaboration_identifier</code> | <code>str</code> | The identifier of the collaboration that the change request is made against. |
| <code>status</code> | <code>[StatusListCollaborationChangeRequestsOrStr](amazon_clean_rooms/models/enums/status_list_collaboration_change_requests.py) \| None</code> | A filter to only return change requests with the specified status.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results that are returned for an API request call.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[ListCollaborationChangeRequestsOutput](amazon_clean_rooms/models/list_collaboration_change_requests_output.py), [ListCollaborationChangeRequestsErrorBody](amazon_clean_rooms/errors/list_collaboration_change_requests_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCollaborationChangeRequestsOutput](amazon_clean_rooms/models/list_collaboration_change_requests_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListCollaborationChangeRequestsErrorBody](amazon_clean_rooms/errors/list_collaboration_change_requests_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_collaboration_change_request(collaboration_identifier: str, change_request_identifier: str, *, body: CollaborationsChangeRequestsRequestUpdateCollaborationChangeRequest | CollaborationsChangeRequestsRequestUpdateCollaborationChangeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateCollaborationChangeRequestOutput, UpdateCollaborationChangeRequestErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing collaboration change request. This operation allows approval actions for pending change requests in collaborations (APPROVE, DENY, CANCEL, COMMIT). For change requests without automatic approval, a member in the collaboration can manually APPROVE or DENY a change request. The collaboration owner can manually CANCEL or COMMIT a change request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.changerequests.with_raw_response.update_collaboration_change_request(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateCollaborationChangeRequestOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCollaborationChangeRequestErrorBody
```

**Async**

```python
result = await async_client.changerequests.with_raw_response.update_collaboration_change_request(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateCollaborationChangeRequestOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCollaborationChangeRequestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>collaboration_identifier</code> | <code>str</code> | The unique identifier of the collaboration that contains the change request to be updated. |
| <code>change_request_identifier</code> | <code>str</code> | The unique identifier of the specific change request to be updated within the collaboration. |
| <code>body</code> | <code>[CollaborationsChangeRequestsRequestUpdateCollaborationChangeRequest](amazon_clean_rooms/models/collaborations_change_requests_request_update_collaboration_change_request.py) \| [CollaborationsChangeRequestsRequestUpdateCollaborationChangeRequestDict](amazon_clean_rooms/models/collaborations_change_requests_request_update_collaboration_change_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[UpdateCollaborationChangeRequestOutput](amazon_clean_rooms/models/update_collaboration_change_request_output.py), [UpdateCollaborationChangeRequestErrorBody](amazon_clean_rooms/errors/update_collaboration_change_request_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateCollaborationChangeRequestOutput](amazon_clean_rooms/models/update_collaboration_change_request_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateCollaborationChangeRequestErrorBody](amazon_clean_rooms/errors/update_collaboration_change_request_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_clean_rooms/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Collaborations

> Source: [Collaborations](amazon_clean_rooms/apis/collaborations.py)

<details>
<summary><code>def create_collaboration(*, body: CollaborationsRequest | CollaborationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateCollaborationOutput, CreateCollaborationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new collaboration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.collaborations.with_raw_response.create_collaboration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateCollaborationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCollaborationErrorBody
```

**Async**

```python
result = await async_client.collaborations.with_raw_response.create_collaboration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateCollaborationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCollaborationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CollaborationsRequest](amazon_clean_rooms/models/collaborations_request.py) \| [CollaborationsRequestDict](amazon_clean_rooms/models/collaborations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[CreateCollaborationOutput](amazon_clean_rooms/models/create_collaboration_output.py), [CreateCollaborationErrorBody](amazon_clean_rooms/errors/create_collaboration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateCollaborationOutput](amazon_clean_rooms/models/create_collaboration_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateCollaborationErrorBody](amazon_clean_rooms/errors/create_collaboration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_clean_rooms/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_collaboration(collaboration_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteCollaborationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a collaboration. It can only be called by the collaboration owner.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.collaborations.with_raw_response.delete_collaboration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCollaborationErrorBody
```

**Async**

```python
result = await async_client.collaborations.with_raw_response.delete_collaboration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCollaborationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>collaboration_identifier</code> | <code>str</code> | The identifier for the collaboration. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteCollaborationErrorBody](amazon_clean_rooms/errors/delete_collaboration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteCollaborationErrorBody](amazon_clean_rooms/errors/delete_collaboration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_collaboration(collaboration_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetCollaborationOutput, GetCollaborationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns metadata about a collaboration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.collaborations.with_raw_response.get_collaboration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCollaborationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCollaborationErrorBody
```

**Async**

```python
result = await async_client.collaborations.with_raw_response.get_collaboration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCollaborationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCollaborationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>collaboration_identifier</code> | <code>str</code> | The identifier for the collaboration. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[GetCollaborationOutput](amazon_clean_rooms/models/get_collaboration_output.py), [GetCollaborationErrorBody](amazon_clean_rooms/errors/get_collaboration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetCollaborationOutput](amazon_clean_rooms/models/get_collaboration_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetCollaborationErrorBody](amazon_clean_rooms/errors/get_collaboration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_collaborations(*, next_token: str | None = None, max_results: int | None = None, member_status: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCollaborationsOutput, ListCollaborationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists collaborations the caller owns, is active in, or has been invited to.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.collaborations.with_raw_response.list_collaborations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCollaborationsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCollaborationsErrorBody
```

**Async**

```python
result = await async_client.collaborations.with_raw_response.list_collaborations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCollaborationsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCollaborationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a `nextToken` even if the `maxResults` value has not been met.<br>**Default**: <code>None</code> |
| <code>member_status</code> | <code>str \| None</code> | The caller's status in a collaboration.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[ListCollaborationsOutput](amazon_clean_rooms/models/list_collaborations_output.py), [ListCollaborationsErrorBody](amazon_clean_rooms/errors/list_collaborations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCollaborationsOutput](amazon_clean_rooms/models/list_collaborations_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListCollaborationsErrorBody](amazon_clean_rooms/errors/list_collaborations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_collaboration(collaboration_identifier: str, *, body: CollaborationsRequestUpdateCollaboration | CollaborationsRequestUpdateCollaborationDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateCollaborationOutput, UpdateCollaborationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates collaboration metadata and can only be called by the collaboration owner.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.collaborations.with_raw_response.update_collaboration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateCollaborationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCollaborationErrorBody
```

**Async**

```python
result = await async_client.collaborations.with_raw_response.update_collaboration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateCollaborationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCollaborationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>collaboration_identifier</code> | <code>str</code> | The identifier for the collaboration. |
| <code>body</code> | <code>[CollaborationsRequestUpdateCollaboration](amazon_clean_rooms/models/collaborations_request_update_collaboration.py) \| [CollaborationsRequestUpdateCollaborationDict](amazon_clean_rooms/models/collaborations_request_update_collaboration.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[UpdateCollaborationOutput](amazon_clean_rooms/models/update_collaboration_output.py), [UpdateCollaborationErrorBody](amazon_clean_rooms/errors/update_collaboration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateCollaborationOutput](amazon_clean_rooms/models/update_collaboration_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateCollaborationErrorBody](amazon_clean_rooms/errors/update_collaboration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ConfiguredTables

> Source: [ConfiguredTables](amazon_clean_rooms/apis/configured_tables.py)

<details>
<summary><code>def create_configured_table(*, body: ConfiguredTablesRequest | ConfiguredTablesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateConfiguredTableOutput, CreateConfiguredTableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new configured table resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.configured_tables.with_raw_response.create_configured_table()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateConfiguredTableOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateConfiguredTableErrorBody
```

**Async**

```python
result = await async_client.configured_tables.with_raw_response.create_configured_table()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateConfiguredTableOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateConfiguredTableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ConfiguredTablesRequest](amazon_clean_rooms/models/configured_tables_request.py) \| [ConfiguredTablesRequestDict](amazon_clean_rooms/models/configured_tables_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[CreateConfiguredTableOutput](amazon_clean_rooms/models/create_configured_table_output.py), [CreateConfiguredTableErrorBody](amazon_clean_rooms/errors/create_configured_table_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateConfiguredTableOutput](amazon_clean_rooms/models/create_configured_table_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateConfiguredTableErrorBody](amazon_clean_rooms/errors/create_configured_table_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_clean_rooms/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_clean_rooms/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_configured_table(configured_table_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteConfiguredTableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a configured table.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.configured_tables.with_raw_response.delete_configured_table("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConfiguredTableErrorBody
```

**Async**

```python
result = await async_client.configured_tables.with_raw_response.delete_configured_table("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConfiguredTableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>configured_table_identifier</code> | <code>str</code> | The unique ID for the configured table to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteConfiguredTableErrorBody](amazon_clean_rooms/errors/delete_configured_table_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteConfiguredTableErrorBody](amazon_clean_rooms/errors/delete_configured_table_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_clean_rooms/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_configured_table(configured_table_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetConfiguredTableOutput, GetConfiguredTableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a configured table.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.configured_tables.with_raw_response.get_configured_table("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetConfiguredTableOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConfiguredTableErrorBody
```

**Async**

```python
result = await async_client.configured_tables.with_raw_response.get_configured_table("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetConfiguredTableOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConfiguredTableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>configured_table_identifier</code> | <code>str</code> | The unique ID for the configured table to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[GetConfiguredTableOutput](amazon_clean_rooms/models/get_configured_table_output.py), [GetConfiguredTableErrorBody](amazon_clean_rooms/errors/get_configured_table_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetConfiguredTableOutput](amazon_clean_rooms/models/get_configured_table_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetConfiguredTableErrorBody](amazon_clean_rooms/errors/get_configured_table_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_configured_tables(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListConfiguredTablesOutput, ListConfiguredTablesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists configured tables.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.configured_tables.with_raw_response.list_configured_tables()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListConfiguredTablesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListConfiguredTablesErrorBody
```

**Async**

```python
result = await async_client.configured_tables.with_raw_response.list_configured_tables()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListConfiguredTablesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListConfiguredTablesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a `nextToken` even if the `maxResults` value has not been met.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[ListConfiguredTablesOutput](amazon_clean_rooms/models/list_configured_tables_output.py), [ListConfiguredTablesErrorBody](amazon_clean_rooms/errors/list_configured_tables_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListConfiguredTablesOutput](amazon_clean_rooms/models/list_configured_tables_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListConfiguredTablesErrorBody](amazon_clean_rooms/errors/list_configured_tables_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_configured_table(configured_table_identifier: str, *, body: ConfiguredTablesRequestUpdateConfiguredTable | ConfiguredTablesRequestUpdateConfiguredTableDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateConfiguredTableOutput, UpdateConfiguredTableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a configured table.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.configured_tables.with_raw_response.update_configured_table("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateConfiguredTableOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConfiguredTableErrorBody
```

**Async**

```python
result = await async_client.configured_tables.with_raw_response.update_configured_table("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateConfiguredTableOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConfiguredTableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>configured_table_identifier</code> | <code>str</code> | The identifier for the configured table to update. Currently accepts the configured table ID. |
| <code>body</code> | <code>[ConfiguredTablesRequestUpdateConfiguredTable](amazon_clean_rooms/models/configured_tables_request_update_configured_table.py) \| [ConfiguredTablesRequestUpdateConfiguredTableDict](amazon_clean_rooms/models/configured_tables_request_update_configured_table.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[UpdateConfiguredTableOutput](amazon_clean_rooms/models/update_configured_table_output.py), [UpdateConfiguredTableErrorBody](amazon_clean_rooms/errors/update_configured_table_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateConfiguredTableOutput](amazon_clean_rooms/models/update_configured_table_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateConfiguredTableErrorBody](amazon_clean_rooms/errors/update_configured_table_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_clean_rooms/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_clean_rooms/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Configuredaudiencemodelassociations

> Source: [Configuredaudiencemodelassociations](amazon_clean_rooms/apis/configuredaudiencemodelassociations.py)

<details>
<summary><code>def create_configured_audience_model_association(membership_identifier: str, *, body: MembershipsConfiguredaudiencemodelassociationsRequest | MembershipsConfiguredaudiencemodelassociationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateConfiguredAudienceModelAssociationOutput, CreateConfiguredAudienceModelAssociationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides the details necessary to create a configured audience model association.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.configuredaudiencemodelassociations.with_raw_response.create_configured_audience_model_association(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateConfiguredAudienceModelAssociationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateConfiguredAudienceModelAssociationErrorBody
```

**Async**

```python
result = await async_client.configuredaudiencemodelassociations.with_raw_response.create_configured_audience_model_association(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateConfiguredAudienceModelAssociationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateConfiguredAudienceModelAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | A unique identifier for one of your memberships for a collaboration. The configured audience model is associated to the collaboration that this membership belongs to. Accepts a membership ID. |
| <code>body</code> | <code>[MembershipsConfiguredaudiencemodelassociationsRequest](amazon_clean_rooms/models/memberships_configuredaudiencemodelassociations_request.py) \| [MembershipsConfiguredaudiencemodelassociationsRequestDict](amazon_clean_rooms/models/memberships_configuredaudiencemodelassociations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[CreateConfiguredAudienceModelAssociationOutput](amazon_clean_rooms/models/create_configured_audience_model_association_output.py), [CreateConfiguredAudienceModelAssociationErrorBody](amazon_clean_rooms/errors/create_configured_audience_model_association_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateConfiguredAudienceModelAssociationOutput](amazon_clean_rooms/models/create_configured_audience_model_association_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateConfiguredAudienceModelAssociationErrorBody](amazon_clean_rooms/errors/create_configured_audience_model_association_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_clean_rooms/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_clean_rooms/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_configured_audience_model_association(configured_audience_model_association_identifier: str, membership_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteConfiguredAudienceModelAssociationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides the information necessary to delete a configured audience model association.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.configuredaudiencemodelassociations.with_raw_response.delete_configured_audience_model_association(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConfiguredAudienceModelAssociationErrorBody
```

**Async**

```python
result = await async_client.configuredaudiencemodelassociations.with_raw_response.delete_configured_audience_model_association(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConfiguredAudienceModelAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>configured_audience_model_association_identifier</code> | <code>str</code> | A unique identifier of the configured audience model association that you want to delete. |
| <code>membership_identifier</code> | <code>str</code> | A unique identifier of the membership that contains the audience model association that you want to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteConfiguredAudienceModelAssociationErrorBody](amazon_clean_rooms/errors/delete_configured_audience_model_association_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteConfiguredAudienceModelAssociationErrorBody](amazon_clean_rooms/errors/delete_configured_audience_model_association_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_collaboration_configured_audience_model_association(collaboration_identifier: str, configured_audience_model_association_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetCollaborationConfiguredAudienceModelAssociationOutput, GetCollaborationConfiguredAudienceModelAssociationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a configured audience model association within a collaboration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.configuredaudiencemodelassociations.with_raw_response.get_collaboration_configured_audience_model_association(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCollaborationConfiguredAudienceModelAssociationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCollaborationConfiguredAudienceModelAssociationErrorBody
```

**Async**

```python
result = await async_client.configuredaudiencemodelassociations.with_raw_response.get_collaboration_configured_audience_model_association(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCollaborationConfiguredAudienceModelAssociationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCollaborationConfiguredAudienceModelAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>collaboration_identifier</code> | <code>str</code> | A unique identifier for the collaboration that the configured audience model association belongs to. Accepts a collaboration ID. |
| <code>configured_audience_model_association_identifier</code> | <code>str</code> | A unique identifier for the configured audience model association that you want to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[GetCollaborationConfiguredAudienceModelAssociationOutput](amazon_clean_rooms/models/get_collaboration_configured_audience_model_association_output.py), [GetCollaborationConfiguredAudienceModelAssociationErrorBody](amazon_clean_rooms/errors/get_collaboration_configured_audience_model_association_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetCollaborationConfiguredAudienceModelAssociationOutput](amazon_clean_rooms/models/get_collaboration_configured_audience_model_association_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetCollaborationConfiguredAudienceModelAssociationErrorBody](amazon_clean_rooms/errors/get_collaboration_configured_audience_model_association_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_configured_audience_model_association(configured_audience_model_association_identifier: str, membership_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetConfiguredAudienceModelAssociationOutput, GetConfiguredAudienceModelAssociationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a configured audience model association.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.configuredaudiencemodelassociations.with_raw_response.get_configured_audience_model_association(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetConfiguredAudienceModelAssociationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConfiguredAudienceModelAssociationErrorBody
```

**Async**

```python
result = await async_client.configuredaudiencemodelassociations.with_raw_response.get_configured_audience_model_association(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetConfiguredAudienceModelAssociationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConfiguredAudienceModelAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>configured_audience_model_association_identifier</code> | <code>str</code> | A unique identifier for the configured audience model association that you want to retrieve. |
| <code>membership_identifier</code> | <code>str</code> | A unique identifier for the membership that contains the configured audience model association that you want to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[GetConfiguredAudienceModelAssociationOutput](amazon_clean_rooms/models/get_configured_audience_model_association_output.py), [GetConfiguredAudienceModelAssociationErrorBody](amazon_clean_rooms/errors/get_configured_audience_model_association_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetConfiguredAudienceModelAssociationOutput](amazon_clean_rooms/models/get_configured_audience_model_association_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetConfiguredAudienceModelAssociationErrorBody](amazon_clean_rooms/errors/get_configured_audience_model_association_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_collaboration_configured_audience_model_associations(collaboration_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCollaborationConfiguredAudienceModelAssociationsOutput, ListCollaborationConfiguredAudienceModelAssociationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists configured audience model associations within a collaboration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.configuredaudiencemodelassociations.with_raw_response.list_collaboration_configured_audience_model_associations(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCollaborationConfiguredAudienceModelAssociationsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCollaborationConfiguredAudienceModelAssociationsErrorBody
```

**Async**

```python
result = await async_client.configuredaudiencemodelassociations.with_raw_response.list_collaboration_configured_audience_model_associations(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCollaborationConfiguredAudienceModelAssociationsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCollaborationConfiguredAudienceModelAssociationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>collaboration_identifier</code> | <code>str</code> | A unique identifier for the collaboration that the configured audience model association belongs to. Accepts a collaboration ID. |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a `nextToken` even if the `maxResults` value has not been met.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[ListCollaborationConfiguredAudienceModelAssociationsOutput](amazon_clean_rooms/models/list_collaboration_configured_audience_model_associations_output.py), [ListCollaborationConfiguredAudienceModelAssociationsErrorBody](amazon_clean_rooms/errors/list_collaboration_configured_audience_model_associations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCollaborationConfiguredAudienceModelAssociationsOutput](amazon_clean_rooms/models/list_collaboration_configured_audience_model_associations_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListCollaborationConfiguredAudienceModelAssociationsErrorBody](amazon_clean_rooms/errors/list_collaboration_configured_audience_model_associations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_configured_audience_model_associations(membership_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListConfiguredAudienceModelAssociationsOutput, ListConfiguredAudienceModelAssociationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists information about requested configured audience model associations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.configuredaudiencemodelassociations.with_raw_response.list_configured_audience_model_associations(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListConfiguredAudienceModelAssociationsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListConfiguredAudienceModelAssociationsErrorBody
```

**Async**

```python
result = await async_client.configuredaudiencemodelassociations.with_raw_response.list_configured_audience_model_associations(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListConfiguredAudienceModelAssociationsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListConfiguredAudienceModelAssociationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | A unique identifier for a membership that contains the configured audience model associations that you want to retrieve. |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a `nextToken` even if the `maxResults` value has not been met.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[ListConfiguredAudienceModelAssociationsOutput](amazon_clean_rooms/models/list_configured_audience_model_associations_output.py), [ListConfiguredAudienceModelAssociationsErrorBody](amazon_clean_rooms/errors/list_configured_audience_model_associations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListConfiguredAudienceModelAssociationsOutput](amazon_clean_rooms/models/list_configured_audience_model_associations_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListConfiguredAudienceModelAssociationsErrorBody](amazon_clean_rooms/errors/list_configured_audience_model_associations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_configured_audience_model_association(configured_audience_model_association_identifier: str, membership_identifier: str, *, body: MembershipsConfiguredaudiencemodelassociationsRequestUpdateConfiguredAudienceModelAssociation | MembershipsConfiguredaudiencemodelassociationsRequestUpdateConfiguredAudienceModelAssociationDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateConfiguredAudienceModelAssociationOutput, UpdateConfiguredAudienceModelAssociationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides the details necessary to update a configured audience model association.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.configuredaudiencemodelassociations.with_raw_response.update_configured_audience_model_association(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateConfiguredAudienceModelAssociationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConfiguredAudienceModelAssociationErrorBody
```

**Async**

```python
result = await async_client.configuredaudiencemodelassociations.with_raw_response.update_configured_audience_model_association(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateConfiguredAudienceModelAssociationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConfiguredAudienceModelAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>configured_audience_model_association_identifier</code> | <code>str</code> | A unique identifier for the configured audience model association that you want to update. |
| <code>membership_identifier</code> | <code>str</code> | A unique identifier of the membership that contains the configured audience model association that you want to update. |
| <code>body</code> | <code>[MembershipsConfiguredaudiencemodelassociationsRequestUpdateConfiguredAudienceModelAssociation](amazon_clean_rooms/models/memberships_configuredaudiencemodelassociations_request_update_configured_audience_model_association.py) \| [MembershipsConfiguredaudiencemodelassociationsRequestUpdateConfiguredAudienceModelAssociationDict](amazon_clean_rooms/models/memberships_configuredaudiencemodelassociations_request_update_configured_audience_model_association.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[UpdateConfiguredAudienceModelAssociationOutput](amazon_clean_rooms/models/update_configured_audience_model_association_output.py), [UpdateConfiguredAudienceModelAssociationErrorBody](amazon_clean_rooms/errors/update_configured_audience_model_association_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateConfiguredAudienceModelAssociationOutput](amazon_clean_rooms/models/update_configured_audience_model_association_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateConfiguredAudienceModelAssociationErrorBody](amazon_clean_rooms/errors/update_configured_audience_model_association_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Configuredtableassociations

> Source: [Configuredtableassociations](amazon_clean_rooms/apis/configuredtableassociations.py)

<details>
<summary><code>def create_configured_table_association(membership_identifier: str, *, body: MembershipsConfiguredTableAssociationsRequest | MembershipsConfiguredTableAssociationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateConfiguredTableAssociationOutput, CreateConfiguredTableAssociationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a configured table association. A configured table association links a configured table with a collaboration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.configuredtableassociations.with_raw_response.create_configured_table_association("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateConfiguredTableAssociationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateConfiguredTableAssociationErrorBody
```

**Async**

```python
result = await async_client.configuredtableassociations.with_raw_response.create_configured_table_association(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateConfiguredTableAssociationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateConfiguredTableAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | A unique identifier for one of your memberships for a collaboration. The configured table is associated to the collaboration that this membership belongs to. Currently accepts a membership ID. |
| <code>body</code> | <code>[MembershipsConfiguredTableAssociationsRequest](amazon_clean_rooms/models/memberships_configured_table_associations_request.py) \| [MembershipsConfiguredTableAssociationsRequestDict](amazon_clean_rooms/models/memberships_configured_table_associations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[CreateConfiguredTableAssociationOutput](amazon_clean_rooms/models/create_configured_table_association_output.py), [CreateConfiguredTableAssociationErrorBody](amazon_clean_rooms/errors/create_configured_table_association_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateConfiguredTableAssociationOutput](amazon_clean_rooms/models/create_configured_table_association_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateConfiguredTableAssociationErrorBody](amazon_clean_rooms/errors/create_configured_table_association_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_clean_rooms/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_clean_rooms/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_configured_table_association(configured_table_association_identifier: str, membership_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteConfiguredTableAssociationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a configured table association.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.configuredtableassociations.with_raw_response.delete_configured_table_association(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConfiguredTableAssociationErrorBody
```

**Async**

```python
result = await async_client.configuredtableassociations.with_raw_response.delete_configured_table_association(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConfiguredTableAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>configured_table_association_identifier</code> | <code>str</code> | The unique ID for the configured table association to be deleted. Currently accepts the configured table ID. |
| <code>membership_identifier</code> | <code>str</code> | A unique identifier for the membership that the configured table association belongs to. Currently accepts the membership ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteConfiguredTableAssociationErrorBody](amazon_clean_rooms/errors/delete_configured_table_association_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteConfiguredTableAssociationErrorBody](amazon_clean_rooms/errors/delete_configured_table_association_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_clean_rooms/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_configured_table_association(configured_table_association_identifier: str, membership_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetConfiguredTableAssociationOutput, GetConfiguredTableAssociationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a configured table association.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.configuredtableassociations.with_raw_response.get_configured_table_association(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetConfiguredTableAssociationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConfiguredTableAssociationErrorBody
```

**Async**

```python
result = await async_client.configuredtableassociations.with_raw_response.get_configured_table_association(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetConfiguredTableAssociationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConfiguredTableAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>configured_table_association_identifier</code> | <code>str</code> | The unique ID for the configured table association to retrieve. Currently accepts the configured table ID. |
| <code>membership_identifier</code> | <code>str</code> | A unique identifier for the membership that the configured table association belongs to. Currently accepts the membership ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[GetConfiguredTableAssociationOutput](amazon_clean_rooms/models/get_configured_table_association_output.py), [GetConfiguredTableAssociationErrorBody](amazon_clean_rooms/errors/get_configured_table_association_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetConfiguredTableAssociationOutput](amazon_clean_rooms/models/get_configured_table_association_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetConfiguredTableAssociationErrorBody](amazon_clean_rooms/errors/get_configured_table_association_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_configured_table_associations(membership_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListConfiguredTableAssociationsOutput, ListConfiguredTableAssociationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists configured table associations for a membership.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.configuredtableassociations.with_raw_response.list_configured_table_associations("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListConfiguredTableAssociationsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListConfiguredTableAssociationsErrorBody
```

**Async**

```python
result = await async_client.configuredtableassociations.with_raw_response.list_configured_table_associations(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListConfiguredTableAssociationsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListConfiguredTableAssociationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | A unique identifier for the membership to list configured table associations for. Currently accepts the membership ID. |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a `nextToken` even if the `maxResults` value has not been met.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[ListConfiguredTableAssociationsOutput](amazon_clean_rooms/models/list_configured_table_associations_output.py), [ListConfiguredTableAssociationsErrorBody](amazon_clean_rooms/errors/list_configured_table_associations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListConfiguredTableAssociationsOutput](amazon_clean_rooms/models/list_configured_table_associations_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListConfiguredTableAssociationsErrorBody](amazon_clean_rooms/errors/list_configured_table_associations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_configured_table_association(configured_table_association_identifier: str, membership_identifier: str, *, body: MembershipsConfiguredTableAssociationsRequestUpdateConfiguredTableAssociation | MembershipsConfiguredTableAssociationsRequestUpdateConfiguredTableAssociationDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateConfiguredTableAssociationOutput, UpdateConfiguredTableAssociationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a configured table association.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.configuredtableassociations.with_raw_response.update_configured_table_association(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateConfiguredTableAssociationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConfiguredTableAssociationErrorBody
```

**Async**

```python
result = await async_client.configuredtableassociations.with_raw_response.update_configured_table_association(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateConfiguredTableAssociationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConfiguredTableAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>configured_table_association_identifier</code> | <code>str</code> | The unique identifier for the configured table association to update. Currently accepts the configured table association ID. |
| <code>membership_identifier</code> | <code>str</code> | The unique ID for the membership that the configured table association belongs to. |
| <code>body</code> | <code>[MembershipsConfiguredTableAssociationsRequestUpdateConfiguredTableAssociation](amazon_clean_rooms/models/memberships_configured_table_associations_request_update_configured_table_association.py) \| [MembershipsConfiguredTableAssociationsRequestUpdateConfiguredTableAssociationDict](amazon_clean_rooms/models/memberships_configured_table_associations_request_update_configured_table_association.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[UpdateConfiguredTableAssociationOutput](amazon_clean_rooms/models/update_configured_table_association_output.py), [UpdateConfiguredTableAssociationErrorBody](amazon_clean_rooms/errors/update_configured_table_association_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateConfiguredTableAssociationOutput](amazon_clean_rooms/models/update_configured_table_association_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateConfiguredTableAssociationErrorBody](amazon_clean_rooms/errors/update_configured_table_association_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_clean_rooms/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Idmappingtables

> Source: [Idmappingtables](amazon_clean_rooms/apis/idmappingtables.py)

<details>
<summary><code>def create_id_mapping_table(membership_identifier: str, *, body: MembershipsIdmappingtablesRequest | MembershipsIdmappingtablesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateIdMappingTableOutput, CreateIdMappingTableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an ID mapping table.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.idmappingtables.with_raw_response.create_id_mapping_table("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateIdMappingTableOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateIdMappingTableErrorBody
```

**Async**

```python
result = await async_client.idmappingtables.with_raw_response.create_id_mapping_table("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateIdMappingTableOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateIdMappingTableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | The unique identifier of the membership that contains the ID mapping table. |
| <code>body</code> | <code>[MembershipsIdmappingtablesRequest](amazon_clean_rooms/models/memberships_idmappingtables_request.py) \| [MembershipsIdmappingtablesRequestDict](amazon_clean_rooms/models/memberships_idmappingtables_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[CreateIdMappingTableOutput](amazon_clean_rooms/models/create_id_mapping_table_output.py), [CreateIdMappingTableErrorBody](amazon_clean_rooms/errors/create_id_mapping_table_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateIdMappingTableOutput](amazon_clean_rooms/models/create_id_mapping_table_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateIdMappingTableErrorBody](amazon_clean_rooms/errors/create_id_mapping_table_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_clean_rooms/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_clean_rooms/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_id_mapping_table(id_mapping_table_identifier: str, membership_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteIdMappingTableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an ID mapping table.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.idmappingtables.with_raw_response.delete_id_mapping_table("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIdMappingTableErrorBody
```

**Async**

```python
result = await async_client.idmappingtables.with_raw_response.delete_id_mapping_table(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIdMappingTableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_mapping_table_identifier</code> | <code>str</code> | The unique identifier of the ID mapping table that you want to delete. |
| <code>membership_identifier</code> | <code>str</code> | The unique identifier of the membership that contains the ID mapping table that you want to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteIdMappingTableErrorBody](amazon_clean_rooms/errors/delete_id_mapping_table_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteIdMappingTableErrorBody](amazon_clean_rooms/errors/delete_id_mapping_table_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_id_mapping_table(id_mapping_table_identifier: str, membership_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetIdMappingTableOutput, GetIdMappingTableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves an ID mapping table.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.idmappingtables.with_raw_response.get_id_mapping_table("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetIdMappingTableOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIdMappingTableErrorBody
```

**Async**

```python
result = await async_client.idmappingtables.with_raw_response.get_id_mapping_table(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetIdMappingTableOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIdMappingTableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_mapping_table_identifier</code> | <code>str</code> | The unique identifier of the ID mapping table identifier that you want to retrieve. |
| <code>membership_identifier</code> | <code>str</code> | The unique identifier of the membership that contains the ID mapping table that you want to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[GetIdMappingTableOutput](amazon_clean_rooms/models/get_id_mapping_table_output.py), [GetIdMappingTableErrorBody](amazon_clean_rooms/errors/get_id_mapping_table_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetIdMappingTableOutput](amazon_clean_rooms/models/get_id_mapping_table_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetIdMappingTableErrorBody](amazon_clean_rooms/errors/get_id_mapping_table_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_id_mapping_tables(membership_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListIdMappingTablesOutput, ListIdMappingTablesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of ID mapping tables.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.idmappingtables.with_raw_response.list_id_mapping_tables("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListIdMappingTablesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIdMappingTablesErrorBody
```

**Async**

```python
result = await async_client.idmappingtables.with_raw_response.list_id_mapping_tables("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListIdMappingTablesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIdMappingTablesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | The unique identifier of the membership that contains the ID mapping tables that you want to view. |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum size of the results that is returned per call. Service chooses a default if it has not been set. Service may return a nextToken even if the maximum results has not been met.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[ListIdMappingTablesOutput](amazon_clean_rooms/models/list_id_mapping_tables_output.py), [ListIdMappingTablesErrorBody](amazon_clean_rooms/errors/list_id_mapping_tables_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListIdMappingTablesOutput](amazon_clean_rooms/models/list_id_mapping_tables_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListIdMappingTablesErrorBody](amazon_clean_rooms/errors/list_id_mapping_tables_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_id_mapping_table(id_mapping_table_identifier: str, membership_identifier: str, *, body: MembershipsIdmappingtablesRequestUpdateIdMappingTable | MembershipsIdmappingtablesRequestUpdateIdMappingTableDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateIdMappingTableOutput, UpdateIdMappingTableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides the details that are necessary to update an ID mapping table.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.idmappingtables.with_raw_response.update_id_mapping_table("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateIdMappingTableOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateIdMappingTableErrorBody
```

**Async**

```python
result = await async_client.idmappingtables.with_raw_response.update_id_mapping_table(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateIdMappingTableOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateIdMappingTableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_mapping_table_identifier</code> | <code>str</code> | The unique identifier of the ID mapping table that you want to update. |
| <code>membership_identifier</code> | <code>str</code> | The unique identifier of the membership that contains the ID mapping table that you want to update. |
| <code>body</code> | <code>[MembershipsIdmappingtablesRequestUpdateIdMappingTable](amazon_clean_rooms/models/memberships_idmappingtables_request_update_id_mapping_table.py) \| [MembershipsIdmappingtablesRequestUpdateIdMappingTableDict](amazon_clean_rooms/models/memberships_idmappingtables_request_update_id_mapping_table.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[UpdateIdMappingTableOutput](amazon_clean_rooms/models/update_id_mapping_table_output.py), [UpdateIdMappingTableErrorBody](amazon_clean_rooms/errors/update_id_mapping_table_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateIdMappingTableOutput](amazon_clean_rooms/models/update_id_mapping_table_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateIdMappingTableErrorBody](amazon_clean_rooms/errors/update_id_mapping_table_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Idnamespaceassociations

> Source: [Idnamespaceassociations](amazon_clean_rooms/apis/idnamespaceassociations.py)

<details>
<summary><code>def create_id_namespace_association(membership_identifier: str, *, body: MembershipsIdnamespaceassociationsRequest | MembershipsIdnamespaceassociationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateIdNamespaceAssociationOutput, CreateIdNamespaceAssociationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an ID namespace association.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.idnamespaceassociations.with_raw_response.create_id_namespace_association("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateIdNamespaceAssociationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateIdNamespaceAssociationErrorBody
```

**Async**

```python
result = await async_client.idnamespaceassociations.with_raw_response.create_id_namespace_association(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateIdNamespaceAssociationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateIdNamespaceAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | The unique identifier of the membership that contains the ID namespace association. |
| <code>body</code> | <code>[MembershipsIdnamespaceassociationsRequest](amazon_clean_rooms/models/memberships_idnamespaceassociations_request.py) \| [MembershipsIdnamespaceassociationsRequestDict](amazon_clean_rooms/models/memberships_idnamespaceassociations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[CreateIdNamespaceAssociationOutput](amazon_clean_rooms/models/create_id_namespace_association_output.py), [CreateIdNamespaceAssociationErrorBody](amazon_clean_rooms/errors/create_id_namespace_association_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateIdNamespaceAssociationOutput](amazon_clean_rooms/models/create_id_namespace_association_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateIdNamespaceAssociationErrorBody](amazon_clean_rooms/errors/create_id_namespace_association_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_clean_rooms/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_clean_rooms/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_id_namespace_association(id_namespace_association_identifier: str, membership_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteIdNamespaceAssociationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an ID namespace association.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.idnamespaceassociations.with_raw_response.delete_id_namespace_association(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIdNamespaceAssociationErrorBody
```

**Async**

```python
result = await async_client.idnamespaceassociations.with_raw_response.delete_id_namespace_association(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIdNamespaceAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_namespace_association_identifier</code> | <code>str</code> | The unique identifier of the ID namespace association that you want to delete. |
| <code>membership_identifier</code> | <code>str</code> | The unique identifier of the membership that contains the ID namespace association that you want to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteIdNamespaceAssociationErrorBody](amazon_clean_rooms/errors/delete_id_namespace_association_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteIdNamespaceAssociationErrorBody](amazon_clean_rooms/errors/delete_id_namespace_association_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_collaboration_id_namespace_association(collaboration_identifier: str, id_namespace_association_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetCollaborationIdNamespaceAssociationOutput, GetCollaborationIdNamespaceAssociationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves an ID namespace association from a specific collaboration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.idnamespaceassociations.with_raw_response.get_collaboration_id_namespace_association(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCollaborationIdNamespaceAssociationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCollaborationIdNamespaceAssociationErrorBody
```

**Async**

```python
result = await async_client.idnamespaceassociations.with_raw_response.get_collaboration_id_namespace_association(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCollaborationIdNamespaceAssociationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCollaborationIdNamespaceAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>collaboration_identifier</code> | <code>str</code> | The unique identifier of the collaboration that contains the ID namespace association that you want to retrieve. |
| <code>id_namespace_association_identifier</code> | <code>str</code> | The unique identifier of the ID namespace association that you want to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[GetCollaborationIdNamespaceAssociationOutput](amazon_clean_rooms/models/get_collaboration_id_namespace_association_output.py), [GetCollaborationIdNamespaceAssociationErrorBody](amazon_clean_rooms/errors/get_collaboration_id_namespace_association_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetCollaborationIdNamespaceAssociationOutput](amazon_clean_rooms/models/get_collaboration_id_namespace_association_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetCollaborationIdNamespaceAssociationErrorBody](amazon_clean_rooms/errors/get_collaboration_id_namespace_association_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_id_namespace_association(id_namespace_association_identifier: str, membership_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetIdNamespaceAssociationOutput, GetIdNamespaceAssociationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves an ID namespace association.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.idnamespaceassociations.with_raw_response.get_id_namespace_association(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetIdNamespaceAssociationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIdNamespaceAssociationErrorBody
```

**Async**

```python
result = await async_client.idnamespaceassociations.with_raw_response.get_id_namespace_association(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetIdNamespaceAssociationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIdNamespaceAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_namespace_association_identifier</code> | <code>str</code> | The unique identifier of the ID namespace association that you want to retrieve. |
| <code>membership_identifier</code> | <code>str</code> | The unique identifier of the membership that contains the ID namespace association that you want to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[GetIdNamespaceAssociationOutput](amazon_clean_rooms/models/get_id_namespace_association_output.py), [GetIdNamespaceAssociationErrorBody](amazon_clean_rooms/errors/get_id_namespace_association_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetIdNamespaceAssociationOutput](amazon_clean_rooms/models/get_id_namespace_association_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetIdNamespaceAssociationErrorBody](amazon_clean_rooms/errors/get_id_namespace_association_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_collaboration_id_namespace_associations(collaboration_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCollaborationIdNamespaceAssociationsOutput, ListCollaborationIdNamespaceAssociationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of the ID namespace associations in a collaboration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.idnamespaceassociations.with_raw_response.list_collaboration_id_namespace_associations(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCollaborationIdNamespaceAssociationsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCollaborationIdNamespaceAssociationsErrorBody
```

**Async**

```python
result = await async_client.idnamespaceassociations.with_raw_response.list_collaboration_id_namespace_associations(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCollaborationIdNamespaceAssociationsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCollaborationIdNamespaceAssociationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>collaboration_identifier</code> | <code>str</code> | The unique identifier of the collaboration that contains the ID namespace associations that you want to retrieve. |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum size of the results that is returned per call. Service chooses a default if it has not been set. Service may return a nextToken even if the maximum results has not been met.&gt;<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[ListCollaborationIdNamespaceAssociationsOutput](amazon_clean_rooms/models/list_collaboration_id_namespace_associations_output.py), [ListCollaborationIdNamespaceAssociationsErrorBody](amazon_clean_rooms/errors/list_collaboration_id_namespace_associations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCollaborationIdNamespaceAssociationsOutput](amazon_clean_rooms/models/list_collaboration_id_namespace_associations_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListCollaborationIdNamespaceAssociationsErrorBody](amazon_clean_rooms/errors/list_collaboration_id_namespace_associations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_id_namespace_associations(membership_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListIdNamespaceAssociationsOutput, ListIdNamespaceAssociationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of ID namespace associations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.idnamespaceassociations.with_raw_response.list_id_namespace_associations("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListIdNamespaceAssociationsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIdNamespaceAssociationsErrorBody
```

**Async**

```python
result = await async_client.idnamespaceassociations.with_raw_response.list_id_namespace_associations(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListIdNamespaceAssociationsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIdNamespaceAssociationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | The unique identifier of the membership that contains the ID namespace association that you want to view. |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum size of the results that is returned per call. Service chooses a default if it has not been set. Service may return a nextToken even if the maximum results has not been met.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[ListIdNamespaceAssociationsOutput](amazon_clean_rooms/models/list_id_namespace_associations_output.py), [ListIdNamespaceAssociationsErrorBody](amazon_clean_rooms/errors/list_id_namespace_associations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListIdNamespaceAssociationsOutput](amazon_clean_rooms/models/list_id_namespace_associations_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListIdNamespaceAssociationsErrorBody](amazon_clean_rooms/errors/list_id_namespace_associations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_id_namespace_association(id_namespace_association_identifier: str, membership_identifier: str, *, body: MembershipsIdnamespaceassociationsRequestUpdateIdNamespaceAssociation | MembershipsIdnamespaceassociationsRequestUpdateIdNamespaceAssociationDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateIdNamespaceAssociationOutput, UpdateIdNamespaceAssociationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides the details that are necessary to update an ID namespace association.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.idnamespaceassociations.with_raw_response.update_id_namespace_association(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateIdNamespaceAssociationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateIdNamespaceAssociationErrorBody
```

**Async**

```python
result = await async_client.idnamespaceassociations.with_raw_response.update_id_namespace_association(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateIdNamespaceAssociationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateIdNamespaceAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_namespace_association_identifier</code> | <code>str</code> | The unique identifier of the ID namespace association that you want to update. |
| <code>membership_identifier</code> | <code>str</code> | The unique identifier of the membership that contains the ID namespace association that you want to update. |
| <code>body</code> | <code>[MembershipsIdnamespaceassociationsRequestUpdateIdNamespaceAssociation](amazon_clean_rooms/models/memberships_idnamespaceassociations_request_update_id_namespace_association.py) \| [MembershipsIdnamespaceassociationsRequestUpdateIdNamespaceAssociationDict](amazon_clean_rooms/models/memberships_idnamespaceassociations_request_update_id_namespace_association.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[UpdateIdNamespaceAssociationOutput](amazon_clean_rooms/models/update_id_namespace_association_output.py), [UpdateIdNamespaceAssociationErrorBody](amazon_clean_rooms/errors/update_id_namespace_association_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateIdNamespaceAssociationOutput](amazon_clean_rooms/models/update_id_namespace_association_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateIdNamespaceAssociationErrorBody](amazon_clean_rooms/errors/update_id_namespace_association_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Intermediatetables

> Source: [Intermediatetables](amazon_clean_rooms/apis/intermediatetables.py)

<details>
<summary><code>def create_intermediate_table(membership_identifier: str, *, body: MembershipsIntermediateTablesRequest | MembershipsIntermediateTablesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateIntermediateTableOutput, CreateIntermediateTableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an intermediate table in a membership. The intermediate table is owned by the member with the CAN_QUERY ability. To populate the table with results, use PopulateIntermediateTable.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.intermediatetables.with_raw_response.create_intermediate_table("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateIntermediateTableOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateIntermediateTableErrorBody
```

**Async**

```python
result = await async_client.intermediatetables.with_raw_response.create_intermediate_table("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateIntermediateTableOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateIntermediateTableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | The unique identifier of the membership where the intermediate table is created. |
| <code>body</code> | <code>[MembershipsIntermediateTablesRequest](amazon_clean_rooms/models/memberships_intermediate_tables_request.py) \| [MembershipsIntermediateTablesRequestDict](amazon_clean_rooms/models/memberships_intermediate_tables_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[CreateIntermediateTableOutput](amazon_clean_rooms/models/create_intermediate_table_output.py), [CreateIntermediateTableErrorBody](amazon_clean_rooms/errors/create_intermediate_table_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateIntermediateTableOutput](amazon_clean_rooms/models/create_intermediate_table_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateIntermediateTableErrorBody](amazon_clean_rooms/errors/create_intermediate_table_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_clean_rooms/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_clean_rooms/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_intermediate_table(membership_identifier: str, intermediate_table_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteIntermediateTableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an intermediate table. The delete is idempotent. Only the intermediate table owner can call this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.intermediatetables.with_raw_response.delete_intermediate_table(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIntermediateTableErrorBody
```

**Async**

```python
result = await async_client.intermediatetables.with_raw_response.delete_intermediate_table(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIntermediateTableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | The unique identifier of the membership that contains the intermediate table. |
| <code>intermediate_table_identifier</code> | <code>str</code> | The unique identifier of the intermediate table to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteIntermediateTableErrorBody](amazon_clean_rooms/errors/delete_intermediate_table_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteIntermediateTableErrorBody](amazon_clean_rooms/errors/delete_intermediate_table_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_clean_rooms/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_intermediate_table(intermediate_table_identifier: str, membership_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetIntermediateTableOutput, GetIntermediateTableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves an intermediate table. Returns the full details of the intermediate table, including schema, table dependencies, inherited constraints, child resources, and status. Only the intermediate table owner can call this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.intermediatetables.with_raw_response.get_intermediate_table(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetIntermediateTableOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIntermediateTableErrorBody
```

**Async**

```python
result = await async_client.intermediatetables.with_raw_response.get_intermediate_table(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetIntermediateTableOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIntermediateTableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>intermediate_table_identifier</code> | <code>str</code> | The unique identifier of the intermediate table to retrieve. |
| <code>membership_identifier</code> | <code>str</code> | The unique identifier of the membership that contains the intermediate table. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[GetIntermediateTableOutput](amazon_clean_rooms/models/get_intermediate_table_output.py), [GetIntermediateTableErrorBody](amazon_clean_rooms/errors/get_intermediate_table_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetIntermediateTableOutput](amazon_clean_rooms/models/get_intermediate_table_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetIntermediateTableErrorBody](amazon_clean_rooms/errors/get_intermediate_table_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_intermediate_tables(membership_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListIntermediateTablesOutput, ListIntermediateTablesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists intermediate tables owned by the caller in a membership. We recommend using pagination to ensure that the operation returns quickly and successfully.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.intermediatetables.with_raw_response.list_intermediate_tables("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListIntermediateTablesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIntermediateTablesErrorBody
```

**Async**

```python
result = await async_client.intermediatetables.with_raw_response.list_intermediate_tables("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListIntermediateTablesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIntermediateTablesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | The unique identifier of the membership for which to list intermediate tables. |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a nextToken even if the maxResults value has not been met.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[ListIntermediateTablesOutput](amazon_clean_rooms/models/list_intermediate_tables_output.py), [ListIntermediateTablesErrorBody](amazon_clean_rooms/errors/list_intermediate_tables_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListIntermediateTablesOutput](amazon_clean_rooms/models/list_intermediate_tables_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListIntermediateTablesErrorBody](amazon_clean_rooms/errors/list_intermediate_tables_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_intermediate_table(intermediate_table_identifier: str, membership_identifier: str, *, body: MembershipsIntermediateTablesRequestUpdateIntermediateTable | MembershipsIntermediateTablesRequestUpdateIntermediateTableDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateIntermediateTableOutput, UpdateIntermediateTableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an intermediate table. You can update the description, KMS key ARN, and column types of existing columns. Only the intermediate table owner can call this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.intermediatetables.with_raw_response.update_intermediate_table(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateIntermediateTableOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateIntermediateTableErrorBody
```

**Async**

```python
result = await async_client.intermediatetables.with_raw_response.update_intermediate_table(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateIntermediateTableOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateIntermediateTableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>intermediate_table_identifier</code> | <code>str</code> | The unique identifier of the intermediate table to update. |
| <code>membership_identifier</code> | <code>str</code> | The unique identifier of the membership that contains the intermediate table. |
| <code>body</code> | <code>[MembershipsIntermediateTablesRequestUpdateIntermediateTable](amazon_clean_rooms/models/memberships_intermediate_tables_request_update_intermediate_table.py) \| [MembershipsIntermediateTablesRequestUpdateIntermediateTableDict](amazon_clean_rooms/models/memberships_intermediate_tables_request_update_intermediate_table.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[UpdateIntermediateTableOutput](amazon_clean_rooms/models/update_intermediate_table_output.py), [UpdateIntermediateTableErrorBody](amazon_clean_rooms/errors/update_intermediate_table_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateIntermediateTableOutput](amazon_clean_rooms/models/update_intermediate_table_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateIntermediateTableErrorBody](amazon_clean_rooms/errors/update_intermediate_table_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Memberships

> Source: [Memberships](amazon_clean_rooms/apis/memberships.py)

<details>
<summary><code>def create_membership(*, body: MembershipsRequest | MembershipsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateMembershipOutput, CreateMembershipErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a membership for a specific collaboration identifier and joins the collaboration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.memberships.with_raw_response.create_membership()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateMembershipOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMembershipErrorBody
```

**Async**

```python
result = await async_client.memberships.with_raw_response.create_membership()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateMembershipOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMembershipErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[MembershipsRequest](amazon_clean_rooms/models/memberships_request.py) \| [MembershipsRequestDict](amazon_clean_rooms/models/memberships_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[CreateMembershipOutput](amazon_clean_rooms/models/create_membership_output.py), [CreateMembershipErrorBody](amazon_clean_rooms/errors/create_membership_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateMembershipOutput](amazon_clean_rooms/models/create_membership_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateMembershipErrorBody](amazon_clean_rooms/errors/create_membership_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_clean_rooms/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_clean_rooms/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_membership(membership_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteMembershipErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a specified membership. All resources under a membership must be deleted.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.memberships.with_raw_response.delete_membership("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMembershipErrorBody
```

**Async**

```python
result = await async_client.memberships.with_raw_response.delete_membership("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMembershipErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | The identifier for a membership resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteMembershipErrorBody](amazon_clean_rooms/errors/delete_membership_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteMembershipErrorBody](amazon_clean_rooms/errors/delete_membership_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_clean_rooms/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_membership(membership_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetMembershipOutput, GetMembershipErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a specified membership for an identifier.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.memberships.with_raw_response.get_membership("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMembershipOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMembershipErrorBody
```

**Async**

```python
result = await async_client.memberships.with_raw_response.get_membership("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMembershipOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMembershipErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | The identifier for a membership resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[GetMembershipOutput](amazon_clean_rooms/models/get_membership_output.py), [GetMembershipErrorBody](amazon_clean_rooms/errors/get_membership_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetMembershipOutput](amazon_clean_rooms/models/get_membership_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetMembershipErrorBody](amazon_clean_rooms/errors/get_membership_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_memberships(*, next_token: str | None = None, max_results: int | None = None, status: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListMembershipsOutput, ListMembershipsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all memberships resources within the caller's account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.memberships.with_raw_response.list_memberships()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListMembershipsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMembershipsErrorBody
```

**Async**

```python
result = await async_client.memberships.with_raw_response.list_memberships()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListMembershipsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMembershipsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a `nextToken` even if the `maxResults` value has not been met.<br>**Default**: <code>None</code> |
| <code>status</code> | <code>str \| None</code> | A filter which will return only memberships in the specified status.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[ListMembershipsOutput](amazon_clean_rooms/models/list_memberships_output.py), [ListMembershipsErrorBody](amazon_clean_rooms/errors/list_memberships_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListMembershipsOutput](amazon_clean_rooms/models/list_memberships_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListMembershipsErrorBody](amazon_clean_rooms/errors/list_memberships_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_membership(membership_identifier: str, *, body: MembershipsRequestUpdateMembership | MembershipsRequestUpdateMembershipDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateMembershipOutput, UpdateMembershipErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a membership.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.memberships.with_raw_response.update_membership("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateMembershipOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateMembershipErrorBody
```

**Async**

```python
result = await async_client.memberships.with_raw_response.update_membership("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateMembershipOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateMembershipErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | The unique identifier of the membership. |
| <code>body</code> | <code>[MembershipsRequestUpdateMembership](amazon_clean_rooms/models/memberships_request_update_membership.py) \| [MembershipsRequestUpdateMembershipDict](amazon_clean_rooms/models/memberships_request_update_membership.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[UpdateMembershipOutput](amazon_clean_rooms/models/update_membership_output.py), [UpdateMembershipErrorBody](amazon_clean_rooms/errors/update_membership_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateMembershipOutput](amazon_clean_rooms/models/update_membership_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateMembershipErrorBody](amazon_clean_rooms/errors/update_membership_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_clean_rooms/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_clean_rooms/apis/operations.py)

<details>
<summary><code>def batch_get_collaboration_analysis_template(collaboration_identifier: str, *, body: CollaborationsBatchAnalysistemplatesRequest | CollaborationsBatchAnalysistemplatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchGetCollaborationAnalysisTemplateOutput, BatchGetCollaborationAnalysisTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves multiple analysis templates within a collaboration by their Amazon Resource Names (ARNs).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.batch_get_collaboration_analysis_template("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetCollaborationAnalysisTemplateOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetCollaborationAnalysisTemplateErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.batch_get_collaboration_analysis_template(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetCollaborationAnalysisTemplateOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetCollaborationAnalysisTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>collaboration_identifier</code> | <code>str</code> | A unique identifier for the collaboration that the analysis templates belong to. Currently accepts collaboration ID. |
| <code>body</code> | <code>[CollaborationsBatchAnalysistemplatesRequest](amazon_clean_rooms/models/collaborations_batch_analysistemplates_request.py) \| [CollaborationsBatchAnalysistemplatesRequestDict](amazon_clean_rooms/models/collaborations_batch_analysistemplates_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[BatchGetCollaborationAnalysisTemplateOutput](amazon_clean_rooms/models/batch_get_collaboration_analysis_template_output.py), [BatchGetCollaborationAnalysisTemplateErrorBody](amazon_clean_rooms/errors/batch_get_collaboration_analysis_template_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchGetCollaborationAnalysisTemplateOutput](amazon_clean_rooms/models/batch_get_collaboration_analysis_template_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchGetCollaborationAnalysisTemplateErrorBody](amazon_clean_rooms/errors/batch_get_collaboration_analysis_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_get_schema(collaboration_identifier: str, *, body: CollaborationsBatchSchemaRequest | CollaborationsBatchSchemaRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchGetSchemaOutput, BatchGetSchemaErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves multiple schemas by their identifiers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.batch_get_schema("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetSchemaOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetSchemaErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.batch_get_schema("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetSchemaOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetSchemaErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>collaboration_identifier</code> | <code>str</code> | A unique identifier for the collaboration that the schemas belong to. Currently accepts collaboration ID. |
| <code>body</code> | <code>[CollaborationsBatchSchemaRequest](amazon_clean_rooms/models/collaborations_batch_schema_request.py) \| [CollaborationsBatchSchemaRequestDict](amazon_clean_rooms/models/collaborations_batch_schema_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[BatchGetSchemaOutput](amazon_clean_rooms/models/batch_get_schema_output.py), [BatchGetSchemaErrorBody](amazon_clean_rooms/errors/batch_get_schema_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchGetSchemaOutput](amazon_clean_rooms/models/batch_get_schema_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchGetSchemaErrorBody](amazon_clean_rooms/errors/batch_get_schema_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_get_schema_analysis_rule(collaboration_identifier: str, *, body: CollaborationsBatchSchemaAnalysisRuleRequest | CollaborationsBatchSchemaAnalysisRuleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchGetSchemaAnalysisRuleOutput, BatchGetSchemaAnalysisRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves multiple analysis rule schemas.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.batch_get_schema_analysis_rule("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetSchemaAnalysisRuleOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetSchemaAnalysisRuleErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.batch_get_schema_analysis_rule("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetSchemaAnalysisRuleOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetSchemaAnalysisRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>collaboration_identifier</code> | <code>str</code> | The unique identifier of the collaboration that contains the schema analysis rule. |
| <code>body</code> | <code>[CollaborationsBatchSchemaAnalysisRuleRequest](amazon_clean_rooms/models/collaborations_batch_schema_analysis_rule_request.py) \| [CollaborationsBatchSchemaAnalysisRuleRequestDict](amazon_clean_rooms/models/collaborations_batch_schema_analysis_rule_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[BatchGetSchemaAnalysisRuleOutput](amazon_clean_rooms/models/batch_get_schema_analysis_rule_output.py), [BatchGetSchemaAnalysisRuleErrorBody](amazon_clean_rooms/errors/batch_get_schema_analysis_rule_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchGetSchemaAnalysisRuleOutput](amazon_clean_rooms/models/batch_get_schema_analysis_rule_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchGetSchemaAnalysisRuleErrorBody](amazon_clean_rooms/errors/batch_get_schema_analysis_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_member(collaboration_identifier: str, account_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteMemberErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified member from a collaboration. The removed member is placed in the Removed status and can't interact with the collaboration. The removed member's data is inaccessible to active members of the collaboration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_member("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMemberErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_member("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMemberErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>collaboration_identifier</code> | <code>str</code> | The unique identifier for the associated collaboration. |
| <code>account_id</code> | <code>str</code> | The account ID of the member to remove. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteMemberErrorBody](amazon_clean_rooms/errors/delete_member_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteMemberErrorBody](amazon_clean_rooms/errors/delete_member_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_clean_rooms/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disallow_intermediate_table(membership_identifier: str, *, body: MembershipsDisallowIntermediateTableRequest | MembershipsDisallowIntermediateTableRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DisallowIntermediateTableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Marks an intermediate table as invalid when it references the caller's base table. The data provider (base table owner) calls this operation, not the intermediate table owner. By default, the operation also marks all descendant intermediate tables as invalid.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.disallow_intermediate_table("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisallowIntermediateTableErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.disallow_intermediate_table("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisallowIntermediateTableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | The unique identifier of the membership that contains the intermediate table to disallow. |
| <code>body</code> | <code>[MembershipsDisallowIntermediateTableRequest](amazon_clean_rooms/models/memberships_disallow_intermediate_table_request.py) \| [MembershipsDisallowIntermediateTableRequestDict](amazon_clean_rooms/models/memberships_disallow_intermediate_table_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;dict&#91;str, Any&#93;, [DisallowIntermediateTableErrorBody](amazon_clean_rooms/errors/disallow_intermediate_table_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DisallowIntermediateTableErrorBody](amazon_clean_rooms/errors/disallow_intermediate_table_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_clean_rooms/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_schema(collaboration_identifier: str, name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetSchemaOutput, GetSchemaErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the schema for a relation within a collaboration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_schema("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSchemaOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSchemaErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_schema("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSchemaOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSchemaErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>collaboration_identifier</code> | <code>str</code> | A unique identifier for the collaboration that the schema belongs to. Currently accepts a collaboration ID. |
| <code>name</code> | <code>str</code> | The name of the relation to retrieve the schema for. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[GetSchemaOutput](amazon_clean_rooms/models/get_schema_output.py), [GetSchemaErrorBody](amazon_clean_rooms/errors/get_schema_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetSchemaOutput](amazon_clean_rooms/models/get_schema_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetSchemaErrorBody](amazon_clean_rooms/errors/get_schema_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_collaboration_privacy_budgets(collaboration_identifier: str, privacy_budget_type: PrivacyBudgetTypeOrStr, *, max_results: int | None = None, next_token: str | None = None, access_budget_resource_arn: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCollaborationPrivacyBudgetsOutput, ListCollaborationPrivacyBudgetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns an array that summarizes each privacy budget in a specified collaboration. The summary includes the collaboration ARN, creation time, creating account, and privacy budget details.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_collaboration_privacy_budgets(
    "some example string", PrivacyBudgetType.DIFFERENTIAL_PRIVACY
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCollaborationPrivacyBudgetsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCollaborationPrivacyBudgetsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_collaboration_privacy_budgets(
    "some example string", PrivacyBudgetType.DIFFERENTIAL_PRIVACY
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCollaborationPrivacyBudgetsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCollaborationPrivacyBudgetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>collaboration_identifier</code> | <code>str</code> | A unique identifier for one of your collaborations. |
| <code>privacy_budget_type</code> | <code>[PrivacyBudgetTypeOrStr](amazon_clean_rooms/models/enums/privacy_budget_type.py)</code> | Specifies the type of the privacy budget. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a `nextToken` even if the `maxResults` value has not been met.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>access_budget_resource_arn</code> | <code>str \| None</code> | The Amazon Resource Name (ARN) of the Configured Table Association (ConfiguredTableAssociation) used to filter privacy budgets.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[ListCollaborationPrivacyBudgetsOutput](amazon_clean_rooms/models/list_collaboration_privacy_budgets_output.py), [ListCollaborationPrivacyBudgetsErrorBody](amazon_clean_rooms/errors/list_collaboration_privacy_budgets_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCollaborationPrivacyBudgetsOutput](amazon_clean_rooms/models/list_collaboration_privacy_budgets_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListCollaborationPrivacyBudgetsErrorBody](amazon_clean_rooms/errors/list_collaboration_privacy_budgets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_intermediate_table_versions(membership_identifier: str, intermediate_table_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListIntermediateTableVersionsOutput, ListIntermediateTableVersionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the version history of an intermediate table. Each call to PopulateIntermediateTable creates a new version. We recommend using pagination to ensure that the operation returns quickly and successfully.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_intermediate_table_versions(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListIntermediateTableVersionsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIntermediateTableVersionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_intermediate_table_versions(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListIntermediateTableVersionsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIntermediateTableVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | The unique identifier of the membership that contains the intermediate table. |
| <code>intermediate_table_identifier</code> | <code>str</code> | The unique identifier of the intermediate table for which to list versions. |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a nextToken even if the maxResults value has not been met.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[ListIntermediateTableVersionsOutput](amazon_clean_rooms/models/list_intermediate_table_versions_output.py), [ListIntermediateTableVersionsErrorBody](amazon_clean_rooms/errors/list_intermediate_table_versions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListIntermediateTableVersionsOutput](amazon_clean_rooms/models/list_intermediate_table_versions_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListIntermediateTableVersionsErrorBody](amazon_clean_rooms/errors/list_intermediate_table_versions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_members(collaboration_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListMembersOutput, ListMembersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all members within a collaboration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_members("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListMembersOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMembersErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_members("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListMembersOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMembersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>collaboration_identifier</code> | <code>str</code> | The identifier of the collaboration in which the members are listed. |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a `nextToken` even if the `maxResults` value has not been met.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[ListMembersOutput](amazon_clean_rooms/models/list_members_output.py), [ListMembersErrorBody](amazon_clean_rooms/errors/list_members_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListMembersOutput](amazon_clean_rooms/models/list_members_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListMembersErrorBody](amazon_clean_rooms/errors/list_members_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_privacy_budgets(membership_identifier: str, privacy_budget_type: PrivacyBudgetTypeOrStr, *, next_token: str | None = None, max_results: int | None = None, access_budget_resource_arn: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPrivacyBudgetsOutput, ListPrivacyBudgetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns detailed information about the privacy budgets in a specified membership.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_privacy_budgets(
    "some example string", PrivacyBudgetType.DIFFERENTIAL_PRIVACY
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPrivacyBudgetsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPrivacyBudgetsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_privacy_budgets(
    "some example string", PrivacyBudgetType.DIFFERENTIAL_PRIVACY
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPrivacyBudgetsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPrivacyBudgetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | A unique identifier for one of your memberships for a collaboration. The privacy budget is retrieved from the collaboration that this membership belongs to. Accepts a membership ID. |
| <code>privacy_budget_type</code> | <code>[PrivacyBudgetTypeOrStr](amazon_clean_rooms/models/enums/privacy_budget_type.py)</code> | The privacy budget type. |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a `nextToken` even if the `maxResults` value has not been met.<br>**Default**: <code>None</code> |
| <code>access_budget_resource_arn</code> | <code>str \| None</code> | The Amazon Resource Name (ARN) of the access budget resource to filter privacy budgets by.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[ListPrivacyBudgetsOutput](amazon_clean_rooms/models/list_privacy_budgets_output.py), [ListPrivacyBudgetsErrorBody](amazon_clean_rooms/errors/list_privacy_budgets_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPrivacyBudgetsOutput](amazon_clean_rooms/models/list_privacy_budgets_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPrivacyBudgetsErrorBody](amazon_clean_rooms/errors/list_privacy_budgets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_schemas(collaboration_identifier: str, *, schema_type: SchemaTypeOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListSchemasOutput, ListSchemasErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the schemas for relations within a collaboration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_schemas("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSchemasOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSchemasErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_schemas("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSchemasOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSchemasErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>collaboration_identifier</code> | <code>str</code> | A unique identifier for the collaboration that the schema belongs to. Currently accepts a collaboration ID. |
| <code>schema_type</code> | <code>[SchemaTypeOrStr](amazon_clean_rooms/models/enums/schema_type.py) \| None</code> | If present, filter schemas by schema type.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a `nextToken` even if the `maxResults` value has not been met.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[ListSchemasOutput](amazon_clean_rooms/models/list_schemas_output.py), [ListSchemasErrorBody](amazon_clean_rooms/errors/list_schemas_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListSchemasOutput](amazon_clean_rooms/models/list_schemas_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListSchemasErrorBody](amazon_clean_rooms/errors/list_schemas_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def populate_id_mapping_table(id_mapping_table_identifier: str, membership_identifier: str, *, body: MembershipsIdmappingtablesPopulateRequest | MembershipsIdmappingtablesPopulateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PopulateIdMappingTableOutput, PopulateIdMappingTableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Defines the information that's necessary to populate an ID mapping table.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.populate_id_mapping_table("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PopulateIdMappingTableOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PopulateIdMappingTableErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.populate_id_mapping_table(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PopulateIdMappingTableOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PopulateIdMappingTableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_mapping_table_identifier</code> | <code>str</code> | The unique identifier of the ID mapping table that you want to populate. |
| <code>membership_identifier</code> | <code>str</code> | The unique identifier of the membership that contains the ID mapping table that you want to populate. |
| <code>body</code> | <code>[MembershipsIdmappingtablesPopulateRequest](amazon_clean_rooms/models/memberships_idmappingtables_populate_request.py) \| [MembershipsIdmappingtablesPopulateRequestDict](amazon_clean_rooms/models/memberships_idmappingtables_populate_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[PopulateIdMappingTableOutput](amazon_clean_rooms/models/populate_id_mapping_table_output.py), [PopulateIdMappingTableErrorBody](amazon_clean_rooms/errors/populate_id_mapping_table_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PopulateIdMappingTableOutput](amazon_clean_rooms/models/populate_id_mapping_table_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[PopulateIdMappingTableErrorBody](amazon_clean_rooms/errors/populate_id_mapping_table_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_clean_rooms/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_clean_rooms/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def populate_intermediate_table(intermediate_table_identifier: str, membership_identifier: str, *, body: MembershipsIntermediateTablesPopulateRequest | MembershipsIntermediateTablesPopulateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PopulateIntermediateTableOutput, PopulateIntermediateTableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Runs the stored query of an intermediate table and makes the results available for querying. Each call creates a new version. Use GetProtectedQuery with the returned analysis ID to track progress. Only the intermediate table owner can call this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.populate_intermediate_table("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PopulateIntermediateTableOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PopulateIntermediateTableErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.populate_intermediate_table(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PopulateIntermediateTableOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PopulateIntermediateTableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>intermediate_table_identifier</code> | <code>str</code> | The unique identifier of the intermediate table to populate. |
| <code>membership_identifier</code> | <code>str</code> | The unique identifier of the membership that contains the intermediate table. |
| <code>body</code> | <code>[MembershipsIntermediateTablesPopulateRequest](amazon_clean_rooms/models/memberships_intermediate_tables_populate_request.py) \| [MembershipsIntermediateTablesPopulateRequestDict](amazon_clean_rooms/models/memberships_intermediate_tables_populate_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[PopulateIntermediateTableOutput](amazon_clean_rooms/models/populate_intermediate_table_output.py), [PopulateIntermediateTableErrorBody](amazon_clean_rooms/errors/populate_intermediate_table_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PopulateIntermediateTableOutput](amazon_clean_rooms/models/populate_intermediate_table_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[PopulateIntermediateTableErrorBody](amazon_clean_rooms/errors/populate_intermediate_table_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_clean_rooms/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_clean_rooms/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def preview_privacy_impact(membership_identifier: str, *, body: MembershipsPreviewprivacyimpactRequest | MembershipsPreviewprivacyimpactRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PreviewPrivacyImpactOutput, PreviewPrivacyImpactErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

An estimate of the number of aggregation functions that the member who can query can run given epsilon and noise parameters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.preview_privacy_impact("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PreviewPrivacyImpactOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PreviewPrivacyImpactErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.preview_privacy_impact("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PreviewPrivacyImpactOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PreviewPrivacyImpactErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | A unique identifier for one of your memberships for a collaboration. Accepts a membership ID. |
| <code>body</code> | <code>[MembershipsPreviewprivacyimpactRequest](amazon_clean_rooms/models/memberships_previewprivacyimpact_request.py) \| [MembershipsPreviewprivacyimpactRequestDict](amazon_clean_rooms/models/memberships_previewprivacyimpact_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[PreviewPrivacyImpactOutput](amazon_clean_rooms/models/preview_privacy_impact_output.py), [PreviewPrivacyImpactErrorBody](amazon_clean_rooms/errors/preview_privacy_impact_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PreviewPrivacyImpactOutput](amazon_clean_rooms/models/preview_privacy_impact_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[PreviewPrivacyImpactErrorBody](amazon_clean_rooms/errors/preview_privacy_impact_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Privacybudgettemplates

> Source: [Privacybudgettemplates](amazon_clean_rooms/apis/privacybudgettemplates.py)

<details>
<summary><code>def create_privacy_budget_template(membership_identifier: str, *, body: MembershipsPrivacybudgettemplatesRequest | MembershipsPrivacybudgettemplatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreatePrivacyBudgetTemplateOutput, CreatePrivacyBudgetTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a privacy budget template for a specified collaboration. Each collaboration can have only one privacy budget template. If you need to change the privacy budget template, use the UpdatePrivacyBudgetTemplate operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.privacybudgettemplates.with_raw_response.create_privacy_budget_template("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePrivacyBudgetTemplateOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePrivacyBudgetTemplateErrorBody
```

**Async**

```python
result = await async_client.privacybudgettemplates.with_raw_response.create_privacy_budget_template(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePrivacyBudgetTemplateOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePrivacyBudgetTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | A unique identifier for one of your memberships for a collaboration. The privacy budget template is created in the collaboration that this membership belongs to. Accepts a membership ID. |
| <code>body</code> | <code>[MembershipsPrivacybudgettemplatesRequest](amazon_clean_rooms/models/memberships_privacybudgettemplates_request.py) \| [MembershipsPrivacybudgettemplatesRequestDict](amazon_clean_rooms/models/memberships_privacybudgettemplates_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[CreatePrivacyBudgetTemplateOutput](amazon_clean_rooms/models/create_privacy_budget_template_output.py), [CreatePrivacyBudgetTemplateErrorBody](amazon_clean_rooms/errors/create_privacy_budget_template_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreatePrivacyBudgetTemplateOutput](amazon_clean_rooms/models/create_privacy_budget_template_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreatePrivacyBudgetTemplateErrorBody](amazon_clean_rooms/errors/create_privacy_budget_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_clean_rooms/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_clean_rooms/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_privacy_budget_template(membership_identifier: str, privacy_budget_template_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeletePrivacyBudgetTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a privacy budget template for a specified collaboration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.privacybudgettemplates.with_raw_response.delete_privacy_budget_template(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePrivacyBudgetTemplateErrorBody
```

**Async**

```python
result = await async_client.privacybudgettemplates.with_raw_response.delete_privacy_budget_template(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePrivacyBudgetTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | A unique identifier for one of your memberships for a collaboration. The privacy budget template is deleted from the collaboration that this membership belongs to. Accepts a membership ID. |
| <code>privacy_budget_template_identifier</code> | <code>str</code> | A unique identifier for your privacy budget template. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;dict&#91;str, Any&#93;, [DeletePrivacyBudgetTemplateErrorBody](amazon_clean_rooms/errors/delete_privacy_budget_template_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeletePrivacyBudgetTemplateErrorBody](amazon_clean_rooms/errors/delete_privacy_budget_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_collaboration_privacy_budget_template(collaboration_identifier: str, privacy_budget_template_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetCollaborationPrivacyBudgetTemplateOutput, GetCollaborationPrivacyBudgetTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns details about a specified privacy budget template.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.privacybudgettemplates.with_raw_response.get_collaboration_privacy_budget_template(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCollaborationPrivacyBudgetTemplateOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCollaborationPrivacyBudgetTemplateErrorBody
```

**Async**

```python
result = await async_client.privacybudgettemplates.with_raw_response.get_collaboration_privacy_budget_template(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCollaborationPrivacyBudgetTemplateOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCollaborationPrivacyBudgetTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>collaboration_identifier</code> | <code>str</code> | A unique identifier for one of your collaborations. |
| <code>privacy_budget_template_identifier</code> | <code>str</code> | A unique identifier for one of your privacy budget templates. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[GetCollaborationPrivacyBudgetTemplateOutput](amazon_clean_rooms/models/get_collaboration_privacy_budget_template_output.py), [GetCollaborationPrivacyBudgetTemplateErrorBody](amazon_clean_rooms/errors/get_collaboration_privacy_budget_template_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetCollaborationPrivacyBudgetTemplateOutput](amazon_clean_rooms/models/get_collaboration_privacy_budget_template_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetCollaborationPrivacyBudgetTemplateErrorBody](amazon_clean_rooms/errors/get_collaboration_privacy_budget_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_privacy_budget_template(membership_identifier: str, privacy_budget_template_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetPrivacyBudgetTemplateOutput, GetPrivacyBudgetTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns details for a specified privacy budget template.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.privacybudgettemplates.with_raw_response.get_privacy_budget_template(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPrivacyBudgetTemplateOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPrivacyBudgetTemplateErrorBody
```

**Async**

```python
result = await async_client.privacybudgettemplates.with_raw_response.get_privacy_budget_template(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPrivacyBudgetTemplateOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPrivacyBudgetTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | A unique identifier for one of your memberships for a collaboration. The privacy budget template is retrieved from the collaboration that this membership belongs to. Accepts a membership ID. |
| <code>privacy_budget_template_identifier</code> | <code>str</code> | A unique identifier for your privacy budget template. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[GetPrivacyBudgetTemplateOutput](amazon_clean_rooms/models/get_privacy_budget_template_output.py), [GetPrivacyBudgetTemplateErrorBody](amazon_clean_rooms/errors/get_privacy_budget_template_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetPrivacyBudgetTemplateOutput](amazon_clean_rooms/models/get_privacy_budget_template_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetPrivacyBudgetTemplateErrorBody](amazon_clean_rooms/errors/get_privacy_budget_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_collaboration_privacy_budget_templates(collaboration_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCollaborationPrivacyBudgetTemplatesOutput, ListCollaborationPrivacyBudgetTemplatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns an array that summarizes each privacy budget template in a specified collaboration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.privacybudgettemplates.with_raw_response.list_collaboration_privacy_budget_templates(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCollaborationPrivacyBudgetTemplatesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCollaborationPrivacyBudgetTemplatesErrorBody
```

**Async**

```python
result = await async_client.privacybudgettemplates.with_raw_response.list_collaboration_privacy_budget_templates(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCollaborationPrivacyBudgetTemplatesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCollaborationPrivacyBudgetTemplatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>collaboration_identifier</code> | <code>str</code> | A unique identifier for one of your collaborations. |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a `nextToken` even if the `maxResults` value has not been met.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[ListCollaborationPrivacyBudgetTemplatesOutput](amazon_clean_rooms/models/list_collaboration_privacy_budget_templates_output.py), [ListCollaborationPrivacyBudgetTemplatesErrorBody](amazon_clean_rooms/errors/list_collaboration_privacy_budget_templates_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCollaborationPrivacyBudgetTemplatesOutput](amazon_clean_rooms/models/list_collaboration_privacy_budget_templates_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListCollaborationPrivacyBudgetTemplatesErrorBody](amazon_clean_rooms/errors/list_collaboration_privacy_budget_templates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_privacy_budget_templates(membership_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPrivacyBudgetTemplatesOutput, ListPrivacyBudgetTemplatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns detailed information about the privacy budget templates in a specified membership.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.privacybudgettemplates.with_raw_response.list_privacy_budget_templates("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPrivacyBudgetTemplatesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPrivacyBudgetTemplatesErrorBody
```

**Async**

```python
result = await async_client.privacybudgettemplates.with_raw_response.list_privacy_budget_templates(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPrivacyBudgetTemplatesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPrivacyBudgetTemplatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | A unique identifier for one of your memberships for a collaboration. The privacy budget templates are retrieved from the collaboration that this membership belongs to. Accepts a membership ID. |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a `nextToken` even if the `maxResults` value has not been met.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[ListPrivacyBudgetTemplatesOutput](amazon_clean_rooms/models/list_privacy_budget_templates_output.py), [ListPrivacyBudgetTemplatesErrorBody](amazon_clean_rooms/errors/list_privacy_budget_templates_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPrivacyBudgetTemplatesOutput](amazon_clean_rooms/models/list_privacy_budget_templates_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPrivacyBudgetTemplatesErrorBody](amazon_clean_rooms/errors/list_privacy_budget_templates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_privacy_budget_template(membership_identifier: str, privacy_budget_template_identifier: str, *, body: MembershipsPrivacybudgettemplatesRequestUpdatePrivacyBudgetTemplate | MembershipsPrivacybudgettemplatesRequestUpdatePrivacyBudgetTemplateDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdatePrivacyBudgetTemplateOutput, UpdatePrivacyBudgetTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the privacy budget template for the specified collaboration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.privacybudgettemplates.with_raw_response.update_privacy_budget_template(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdatePrivacyBudgetTemplateOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePrivacyBudgetTemplateErrorBody
```

**Async**

```python
result = await async_client.privacybudgettemplates.with_raw_response.update_privacy_budget_template(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdatePrivacyBudgetTemplateOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePrivacyBudgetTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | A unique identifier for one of your memberships for a collaboration. The privacy budget template is updated in the collaboration that this membership belongs to. Accepts a membership ID. |
| <code>privacy_budget_template_identifier</code> | <code>str</code> | A unique identifier for your privacy budget template that you want to update. |
| <code>body</code> | <code>[MembershipsPrivacybudgettemplatesRequestUpdatePrivacyBudgetTemplate](amazon_clean_rooms/models/memberships_privacybudgettemplates_request_update_privacy_budget_template.py) \| [MembershipsPrivacybudgettemplatesRequestUpdatePrivacyBudgetTemplateDict](amazon_clean_rooms/models/memberships_privacybudgettemplates_request_update_privacy_budget_template.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[UpdatePrivacyBudgetTemplateOutput](amazon_clean_rooms/models/update_privacy_budget_template_output.py), [UpdatePrivacyBudgetTemplateErrorBody](amazon_clean_rooms/errors/update_privacy_budget_template_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdatePrivacyBudgetTemplateOutput](amazon_clean_rooms/models/update_privacy_budget_template_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdatePrivacyBudgetTemplateErrorBody](amazon_clean_rooms/errors/update_privacy_budget_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_clean_rooms/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ProtectedQueries

> Source: [ProtectedQueries](amazon_clean_rooms/apis/protected_queries.py)

<details>
<summary><code>def get_protected_query(membership_identifier: str, protected_query_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetProtectedQueryOutput, GetProtectedQueryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns query processing metadata.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.protected_queries.with_raw_response.get_protected_query("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetProtectedQueryOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProtectedQueryErrorBody
```

**Async**

```python
result = await async_client.protected_queries.with_raw_response.get_protected_query(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetProtectedQueryOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProtectedQueryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | The identifier for a membership in a protected query instance. |
| <code>protected_query_identifier</code> | <code>str</code> | The identifier for a protected query instance. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[GetProtectedQueryOutput](amazon_clean_rooms/models/get_protected_query_output.py), [GetProtectedQueryErrorBody](amazon_clean_rooms/errors/get_protected_query_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetProtectedQueryOutput](amazon_clean_rooms/models/get_protected_query_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetProtectedQueryErrorBody](amazon_clean_rooms/errors/get_protected_query_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_protected_queries(membership_identifier: str, *, status: str | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListProtectedQueriesOutput, ListProtectedQueriesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists protected queries, sorted by the most recent query.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.protected_queries.with_raw_response.list_protected_queries("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListProtectedQueriesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProtectedQueriesErrorBody
```

**Async**

```python
result = await async_client.protected_queries.with_raw_response.list_protected_queries("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListProtectedQueriesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProtectedQueriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | The identifier for the membership in the collaboration. |
| <code>status</code> | <code>str \| None</code> | A filter on the status of the protected query.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a `nextToken` even if the `maxResults` value has not been met.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[ListProtectedQueriesOutput](amazon_clean_rooms/models/list_protected_queries_output.py), [ListProtectedQueriesErrorBody](amazon_clean_rooms/errors/list_protected_queries_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListProtectedQueriesOutput](amazon_clean_rooms/models/list_protected_queries_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListProtectedQueriesErrorBody](amazon_clean_rooms/errors/list_protected_queries_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_protected_query(membership_identifier: str, *, body: MembershipsProtectedQueriesRequestStartProtectedQuery | MembershipsProtectedQueriesRequestStartProtectedQueryDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartProtectedQueryOutput, StartProtectedQueryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a protected query that is started by Clean Rooms.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.protected_queries.with_raw_response.start_protected_query("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartProtectedQueryOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartProtectedQueryErrorBody
```

**Async**

```python
result = await async_client.protected_queries.with_raw_response.start_protected_query("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartProtectedQueryOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartProtectedQueryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | A unique identifier for the membership to run this query against. Currently accepts a membership ID. |
| <code>body</code> | <code>[MembershipsProtectedQueriesRequestStartProtectedQuery](amazon_clean_rooms/models/memberships_protected_queries_request_start_protected_query.py) \| [MembershipsProtectedQueriesRequestStartProtectedQueryDict](amazon_clean_rooms/models/memberships_protected_queries_request_start_protected_query.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[StartProtectedQueryOutput](amazon_clean_rooms/models/start_protected_query_output.py), [StartProtectedQueryErrorBody](amazon_clean_rooms/errors/start_protected_query_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartProtectedQueryOutput](amazon_clean_rooms/models/start_protected_query_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartProtectedQueryErrorBody](amazon_clean_rooms/errors/start_protected_query_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_clean_rooms/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_protected_query(membership_identifier: str, protected_query_identifier: str, *, body: MembershipsProtectedQueriesRequest | MembershipsProtectedQueriesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateProtectedQueryOutput, UpdateProtectedQueryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the processing of a currently running query.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.protected_queries.with_raw_response.update_protected_query("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateProtectedQueryOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProtectedQueryErrorBody
```

**Async**

```python
result = await async_client.protected_queries.with_raw_response.update_protected_query(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateProtectedQueryOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProtectedQueryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | The identifier for a member of a protected query instance. |
| <code>protected_query_identifier</code> | <code>str</code> | The identifier for a protected query instance. |
| <code>body</code> | <code>[MembershipsProtectedQueriesRequest](amazon_clean_rooms/models/memberships_protected_queries_request.py) \| [MembershipsProtectedQueriesRequestDict](amazon_clean_rooms/models/memberships_protected_queries_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[UpdateProtectedQueryOutput](amazon_clean_rooms/models/update_protected_query_output.py), [UpdateProtectedQueryErrorBody](amazon_clean_rooms/errors/update_protected_query_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateProtectedQueryOutput](amazon_clean_rooms/models/update_protected_query_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateProtectedQueryErrorBody](amazon_clean_rooms/errors/update_protected_query_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_clean_rooms/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Protectedjobs

> Source: [Protectedjobs](amazon_clean_rooms/apis/protectedjobs.py)

<details>
<summary><code>def get_protected_job(membership_identifier: str, protected_job_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetProtectedJobOutput, GetProtectedJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns job processing metadata.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.protectedjobs.with_raw_response.get_protected_job("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetProtectedJobOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProtectedJobErrorBody
```

**Async**

```python
result = await async_client.protectedjobs.with_raw_response.get_protected_job(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetProtectedJobOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProtectedJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | The identifier for a membership in a protected job instance. |
| <code>protected_job_identifier</code> | <code>str</code> | The identifier for the protected job instance. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[GetProtectedJobOutput](amazon_clean_rooms/models/get_protected_job_output.py), [GetProtectedJobErrorBody](amazon_clean_rooms/errors/get_protected_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetProtectedJobOutput](amazon_clean_rooms/models/get_protected_job_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetProtectedJobErrorBody](amazon_clean_rooms/errors/get_protected_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_protected_jobs(membership_identifier: str, *, status: StatusListProtectedJobsOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListProtectedJobsOutput, ListProtectedJobsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists protected jobs, sorted by most recent job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.protectedjobs.with_raw_response.list_protected_jobs("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListProtectedJobsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProtectedJobsErrorBody
```

**Async**

```python
result = await async_client.protectedjobs.with_raw_response.list_protected_jobs("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListProtectedJobsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProtectedJobsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | The identifier for the membership in the collaboration. |
| <code>status</code> | <code>[StatusListProtectedJobsOrStr](amazon_clean_rooms/models/enums/status_list_protected_jobs.py) \| None</code> | A filter on the status of the protected job.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results that are returned for an API request call. The service chooses a default number if you don't set one. The service might return a `nextToken` even if the `maxResults` value has not been met.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[ListProtectedJobsOutput](amazon_clean_rooms/models/list_protected_jobs_output.py), [ListProtectedJobsErrorBody](amazon_clean_rooms/errors/list_protected_jobs_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListProtectedJobsOutput](amazon_clean_rooms/models/list_protected_jobs_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListProtectedJobsErrorBody](amazon_clean_rooms/errors/list_protected_jobs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_protected_job(membership_identifier: str, *, body: MembershipsProtectedJobsRequestStartProtectedJob | MembershipsProtectedJobsRequestStartProtectedJobDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartProtectedJobOutput, StartProtectedJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a protected job that is started by Clean Rooms.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.protectedjobs.with_raw_response.start_protected_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartProtectedJobOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartProtectedJobErrorBody
```

**Async**

```python
result = await async_client.protectedjobs.with_raw_response.start_protected_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartProtectedJobOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartProtectedJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | A unique identifier for the membership to run this job against. Currently accepts a membership ID. |
| <code>body</code> | <code>[MembershipsProtectedJobsRequestStartProtectedJob](amazon_clean_rooms/models/memberships_protected_jobs_request_start_protected_job.py) \| [MembershipsProtectedJobsRequestStartProtectedJobDict](amazon_clean_rooms/models/memberships_protected_jobs_request_start_protected_job.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[StartProtectedJobOutput](amazon_clean_rooms/models/start_protected_job_output.py), [StartProtectedJobErrorBody](amazon_clean_rooms/errors/start_protected_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartProtectedJobOutput](amazon_clean_rooms/models/start_protected_job_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartProtectedJobErrorBody](amazon_clean_rooms/errors/start_protected_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_clean_rooms/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_protected_job(membership_identifier: str, protected_job_identifier: str, *, body: MembershipsProtectedJobsRequest | MembershipsProtectedJobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateProtectedJobOutput, UpdateProtectedJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the processing of a currently running job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.protectedjobs.with_raw_response.update_protected_job("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateProtectedJobOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProtectedJobErrorBody
```

**Async**

```python
result = await async_client.protectedjobs.with_raw_response.update_protected_job(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateProtectedJobOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProtectedJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>membership_identifier</code> | <code>str</code> | The identifier for a member of a protected job instance. |
| <code>protected_job_identifier</code> | <code>str</code> | The identifier of the protected job to update. |
| <code>body</code> | <code>[MembershipsProtectedJobsRequest](amazon_clean_rooms/models/memberships_protected_jobs_request.py) \| [MembershipsProtectedJobsRequestDict](amazon_clean_rooms/models/memberships_protected_jobs_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[UpdateProtectedJobOutput](amazon_clean_rooms/models/update_protected_job_output.py), [UpdateProtectedJobErrorBody](amazon_clean_rooms/errors/update_protected_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateProtectedJobOutput](amazon_clean_rooms/models/update_protected_job_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateProtectedJobErrorBody](amazon_clean_rooms/errors/update_protected_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_clean_rooms/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_clean_rooms/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_clean_rooms/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_clean_rooms/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_clean_rooms/apis/tags.py)

<details>
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTagsForResourceOutput, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all of the tags that have been added to a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) associated with the resource you want to list tags on. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;[ListTagsForResourceOutput](amazon_clean_rooms/models/list_tags_for_resource_output.py), [ListTagsForResourceErrorBody](amazon_clean_rooms/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTagsForResourceOutput](amazon_clean_rooms/models/list_tags_for_resource_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_clean_rooms/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: ListTagsForResourceOutput | ListTagsForResourceOutputDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Tags a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) associated with the resource you want to tag. |
| <code>body</code> | <code>[ListTagsForResourceOutput](amazon_clean_rooms/models/list_tags_for_resource_output.py) \| [ListTagsForResourceOutputDict](amazon_clean_rooms/models/list_tags_for_resource_output.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResourceErrorBody](amazon_clean_rooms/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_clean_rooms/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes a tag or list of tags from a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) associated with the resource you want to remove the tag from. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | A list of key names of tags to be removed. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_clean_rooms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_clean_rooms/core/results.py)&#91;dict&#91;str, Any&#93;, [UntagResourceErrorBody](amazon_clean_rooms/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_clean_rooms/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_clean_rooms/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_clean_rooms/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_clean_rooms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

