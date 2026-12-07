# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonCleanRoomsClient](amazon_clean_rooms/client.py)

## Analysislogexports

> Source: [Analysislogexports](amazon_clean_rooms/apis/analysislogexports.py)

<details>
<summary><code>def get_analysis_log_export(membership_identifier: str, analysis_log_export_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> GetAnalysisLogExportOutput</code></summary>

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
try:
    response = client.analysislogexports.get_analysis_log_export("some example string", "some example string")
    # TODO: Handle 'response' of type GetAnalysisLogExportOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAnalysisLogExportErrorBody
```

**Async**

```python
try:
    response = await async_client.analysislogexports.get_analysis_log_export(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetAnalysisLogExportOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAnalysisLogExportErrorBody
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

**OnSuccess**: <code>[GetAnalysisLogExportOutput](amazon_clean_rooms/models/get_analysis_log_export_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[GetAnalysisLogExportErrorBody](amazon_clean_rooms/errors/get_analysis_log_export_error.py)&#93;</code>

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
<summary><code>def list_analysis_log_exports(membership_identifier: str, *, analysis_identifier: str | None = None, status: StatusListAnalysisLogExportsOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListAnalysisLogExportsOutput</code></summary>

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
try:
    response = client.analysislogexports.list_analysis_log_exports("some example string")
    # TODO: Handle 'response' of type ListAnalysisLogExportsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAnalysisLogExportsErrorBody
```

**Async**

```python
try:
    response = await async_client.analysislogexports.list_analysis_log_exports("some example string")
    # TODO: Handle 'response' of type ListAnalysisLogExportsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAnalysisLogExportsErrorBody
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

**OnSuccess**: <code>[ListAnalysisLogExportsOutput](amazon_clean_rooms/models/list_analysis_log_exports_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[ListAnalysisLogExportsErrorBody](amazon_clean_rooms/errors/list_analysis_log_exports_error.py)&#93;</code>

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
<summary><code>def start_analysis_log_export(membership_identifier: str, *, body: MembershipsAnalysislogexportsRequest | MembershipsAnalysislogexportsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartAnalysisLogExportOutput</code></summary>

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
try:
    response = client.analysislogexports.start_analysis_log_export("some example string")
    # TODO: Handle 'response' of type StartAnalysisLogExportOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartAnalysisLogExportErrorBody
```

**Async**

```python
try:
    response = await async_client.analysislogexports.start_analysis_log_export("some example string")
    # TODO: Handle 'response' of type StartAnalysisLogExportOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartAnalysisLogExportErrorBody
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

**OnSuccess**: <code>[StartAnalysisLogExportOutput](amazon_clean_rooms/models/start_analysis_log_export_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[StartAnalysisLogExportErrorBody](amazon_clean_rooms/errors/start_analysis_log_export_error.py)&#93;</code>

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
<summary><code>def create_configured_table_analysis_rule(configured_table_identifier: str, *, body: ConfiguredTablesAnalysisRuleRequest | ConfiguredTablesAnalysisRuleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateConfiguredTableAnalysisRuleOutput</code></summary>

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
try:
    response = client.analysisrule_api.create_configured_table_analysis_rule("some example string")
    # TODO: Handle 'response' of type CreateConfiguredTableAnalysisRuleOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateConfiguredTableAnalysisRuleErrorBody
```

**Async**

```python
try:
    response = await async_client.analysisrule_api.create_configured_table_analysis_rule("some example string")
    # TODO: Handle 'response' of type CreateConfiguredTableAnalysisRuleOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateConfiguredTableAnalysisRuleErrorBody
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

**OnSuccess**: <code>[CreateConfiguredTableAnalysisRuleOutput](amazon_clean_rooms/models/create_configured_table_analysis_rule_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[CreateConfiguredTableAnalysisRuleErrorBody](amazon_clean_rooms/errors/create_configured_table_analysis_rule_error.py)&#93;</code>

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
<summary><code>def create_configured_table_association_analysis_rule(membership_identifier: str, configured_table_association_identifier: str, *, body: MembershipsConfiguredTableAssociationsAnalysisRuleRequest | MembershipsConfiguredTableAssociationsAnalysisRuleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateConfiguredTableAssociationAnalysisRuleOutput</code></summary>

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
try:
    response = client.analysisrule_api.create_configured_table_association_analysis_rule(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type CreateConfiguredTableAssociationAnalysisRuleOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateConfiguredTableAssociationAnalysisRuleErrorBody
```

**Async**

```python
try:
    response = await async_client.analysisrule_api.create_configured_table_association_analysis_rule(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type CreateConfiguredTableAssociationAnalysisRuleOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateConfiguredTableAssociationAnalysisRuleErrorBody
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

**OnSuccess**: <code>[CreateConfiguredTableAssociationAnalysisRuleOutput](amazon_clean_rooms/models/create_configured_table_association_analysis_rule_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[CreateConfiguredTableAssociationAnalysisRuleErrorBody](amazon_clean_rooms/errors/create_configured_table_association_analysis_rule_error.py)&#93;</code>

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
<summary><code>def create_intermediate_table_analysis_rule(membership_identifier: str, intermediate_table_identifier: str, *, body: MembershipsIntermediateTablesAnalysisRuleRequest | MembershipsIntermediateTablesAnalysisRuleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateIntermediateTableAnalysisRuleOutput</code></summary>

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
try:
    response = client.analysisrule_api.create_intermediate_table_analysis_rule(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type CreateIntermediateTableAnalysisRuleOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateIntermediateTableAnalysisRuleErrorBody
```

**Async**

```python
try:
    response = await async_client.analysisrule_api.create_intermediate_table_analysis_rule(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type CreateIntermediateTableAnalysisRuleOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateIntermediateTableAnalysisRuleErrorBody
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

**OnSuccess**: <code>[CreateIntermediateTableAnalysisRuleOutput](amazon_clean_rooms/models/create_intermediate_table_analysis_rule_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[CreateIntermediateTableAnalysisRuleErrorBody](amazon_clean_rooms/errors/create_intermediate_table_analysis_rule_error.py)&#93;</code>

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
<summary><code>def delete_configured_table_analysis_rule(configured_table_identifier: str, analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.analysisrule_api.delete_configured_table_analysis_rule(
        "some example string", AnalysisRuleTypeVariantUrhsjb.AGGREGATION
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteConfiguredTableAnalysisRuleErrorBody
```

**Async**

```python
try:
    response = await async_client.analysisrule_api.delete_configured_table_analysis_rule(
        "some example string", AnalysisRuleTypeVariantUrhsjb.AGGREGATION
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteConfiguredTableAnalysisRuleErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[DeleteConfiguredTableAnalysisRuleErrorBody](amazon_clean_rooms/errors/delete_configured_table_analysis_rule_error.py)&#93;</code>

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
<summary><code>def delete_configured_table_association_analysis_rule(membership_identifier: str, configured_table_association_identifier: str, analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.analysisrule_api.delete_configured_table_association_analysis_rule(
        "some example string", "some example string", AnalysisRuleTypeVariantUrhsjb.AGGREGATION
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteConfiguredTableAssociationAnalysisRuleErrorBody
```

**Async**

```python
try:
    response = await async_client.analysisrule_api.delete_configured_table_association_analysis_rule(
        "some example string", "some example string", AnalysisRuleTypeVariantUrhsjb.AGGREGATION
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteConfiguredTableAssociationAnalysisRuleErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[DeleteConfiguredTableAssociationAnalysisRuleErrorBody](amazon_clean_rooms/errors/delete_configured_table_association_analysis_rule_error.py)&#93;</code>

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
<summary><code>def delete_intermediate_table_analysis_rule(membership_identifier: str, intermediate_table_identifier: str, analysis_rule_type: AnalysisRuleTypeWithoutAggregationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.analysisrule_api.delete_intermediate_table_analysis_rule(
        "some example string", "some example string", AnalysisRuleTypeWithoutAggregation.CUSTOM
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteIntermediateTableAnalysisRuleErrorBody
```

**Async**

```python
try:
    response = await async_client.analysisrule_api.delete_intermediate_table_analysis_rule(
        "some example string", "some example string", AnalysisRuleTypeWithoutAggregation.CUSTOM
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteIntermediateTableAnalysisRuleErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[DeleteIntermediateTableAnalysisRuleErrorBody](amazon_clean_rooms/errors/delete_intermediate_table_analysis_rule_error.py)&#93;</code>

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
<summary><code>def get_configured_table_analysis_rule(configured_table_identifier: str, analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr, *, request_options: RequestOptionsOrDict | None = None) -> GetConfiguredTableAnalysisRuleOutput</code></summary>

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
try:
    response = client.analysisrule_api.get_configured_table_analysis_rule(
        "some example string", AnalysisRuleTypeVariantUrhsjb.AGGREGATION
    )
    # TODO: Handle 'response' of type GetConfiguredTableAnalysisRuleOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetConfiguredTableAnalysisRuleErrorBody
```

**Async**

```python
try:
    response = await async_client.analysisrule_api.get_configured_table_analysis_rule(
        "some example string", AnalysisRuleTypeVariantUrhsjb.AGGREGATION
    )
    # TODO: Handle 'response' of type GetConfiguredTableAnalysisRuleOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetConfiguredTableAnalysisRuleErrorBody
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

**OnSuccess**: <code>[GetConfiguredTableAnalysisRuleOutput](amazon_clean_rooms/models/get_configured_table_analysis_rule_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[GetConfiguredTableAnalysisRuleErrorBody](amazon_clean_rooms/errors/get_configured_table_analysis_rule_error.py)&#93;</code>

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
<summary><code>def get_configured_table_association_analysis_rule(membership_identifier: str, configured_table_association_identifier: str, analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr, *, request_options: RequestOptionsOrDict | None = None) -> GetConfiguredTableAssociationAnalysisRuleOutput</code></summary>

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
try:
    response = client.analysisrule_api.get_configured_table_association_analysis_rule(
        "some example string", "some example string", AnalysisRuleTypeVariantUrhsjb.AGGREGATION
    )
    # TODO: Handle 'response' of type GetConfiguredTableAssociationAnalysisRuleOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetConfiguredTableAssociationAnalysisRuleErrorBody
```

**Async**

```python
try:
    response = await async_client.analysisrule_api.get_configured_table_association_analysis_rule(
        "some example string", "some example string", AnalysisRuleTypeVariantUrhsjb.AGGREGATION
    )
    # TODO: Handle 'response' of type GetConfiguredTableAssociationAnalysisRuleOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetConfiguredTableAssociationAnalysisRuleErrorBody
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

**OnSuccess**: <code>[GetConfiguredTableAssociationAnalysisRuleOutput](amazon_clean_rooms/models/get_configured_table_association_analysis_rule_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[GetConfiguredTableAssociationAnalysisRuleErrorBody](amazon_clean_rooms/errors/get_configured_table_association_analysis_rule_error.py)&#93;</code>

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
<summary><code>def get_intermediate_table_analysis_rule(membership_identifier: str, intermediate_table_identifier: str, analysis_rule_type: AnalysisRuleTypeWithoutAggregationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> GetIntermediateTableAnalysisRuleOutput</code></summary>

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
try:
    response = client.analysisrule_api.get_intermediate_table_analysis_rule(
        "some example string", "some example string", AnalysisRuleTypeWithoutAggregation.CUSTOM
    )
    # TODO: Handle 'response' of type GetIntermediateTableAnalysisRuleOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIntermediateTableAnalysisRuleErrorBody
```

**Async**

```python
try:
    response = await async_client.analysisrule_api.get_intermediate_table_analysis_rule(
        "some example string", "some example string", AnalysisRuleTypeWithoutAggregation.CUSTOM
    )
    # TODO: Handle 'response' of type GetIntermediateTableAnalysisRuleOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIntermediateTableAnalysisRuleErrorBody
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

**OnSuccess**: <code>[GetIntermediateTableAnalysisRuleOutput](amazon_clean_rooms/models/get_intermediate_table_analysis_rule_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[GetIntermediateTableAnalysisRuleErrorBody](amazon_clean_rooms/errors/get_intermediate_table_analysis_rule_error.py)&#93;</code>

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
<summary><code>def get_schema_analysis_rule(collaboration_identifier: str, name: str, type_: TypeGetSchemaAnalysisRuleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> GetSchemaAnalysisRuleOutput</code></summary>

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
try:
    response = client.analysisrule_api.get_schema_analysis_rule(
        "some example string", "some example string", TypeGetSchemaAnalysisRule.AGGREGATION
    )
    # TODO: Handle 'response' of type GetSchemaAnalysisRuleOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSchemaAnalysisRuleErrorBody
```

**Async**

```python
try:
    response = await async_client.analysisrule_api.get_schema_analysis_rule(
        "some example string", "some example string", TypeGetSchemaAnalysisRule.AGGREGATION
    )
    # TODO: Handle 'response' of type GetSchemaAnalysisRuleOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSchemaAnalysisRuleErrorBody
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

**OnSuccess**: <code>[GetSchemaAnalysisRuleOutput](amazon_clean_rooms/models/get_schema_analysis_rule_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[GetSchemaAnalysisRuleErrorBody](amazon_clean_rooms/errors/get_schema_analysis_rule_error.py)&#93;</code>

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
<summary><code>def update_configured_table_analysis_rule(configured_table_identifier: str, analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr, *, body: ConfiguredTablesAnalysisRuleRequestUpdateConfiguredTableAnalysisRule | ConfiguredTablesAnalysisRuleRequestUpdateConfiguredTableAnalysisRuleDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateConfiguredTableAnalysisRuleOutput</code></summary>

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
try:
    response = client.analysisrule_api.update_configured_table_analysis_rule(
        "some example string", AnalysisRuleTypeVariantUrhsjb.AGGREGATION
    )
    # TODO: Handle 'response' of type UpdateConfiguredTableAnalysisRuleOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateConfiguredTableAnalysisRuleErrorBody
```

**Async**

```python
try:
    response = await async_client.analysisrule_api.update_configured_table_analysis_rule(
        "some example string", AnalysisRuleTypeVariantUrhsjb.AGGREGATION
    )
    # TODO: Handle 'response' of type UpdateConfiguredTableAnalysisRuleOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateConfiguredTableAnalysisRuleErrorBody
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

**OnSuccess**: <code>[UpdateConfiguredTableAnalysisRuleOutput](amazon_clean_rooms/models/update_configured_table_analysis_rule_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[UpdateConfiguredTableAnalysisRuleErrorBody](amazon_clean_rooms/errors/update_configured_table_analysis_rule_error.py)&#93;</code>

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
<summary><code>def update_configured_table_association_analysis_rule(membership_identifier: str, configured_table_association_identifier: str, analysis_rule_type: AnalysisRuleTypeVariantUrhsjbOrStr, *, body: MembershipsConfiguredTableAssociationsAnalysisRuleAnalysisRuleTypeRequest | MembershipsConfiguredTableAssociationsAnalysisRuleAnalysisRuleTypeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateConfiguredTableAssociationAnalysisRuleOutput</code></summary>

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
try:
    response = client.analysisrule_api.update_configured_table_association_analysis_rule(
        "some example string", "some example string", AnalysisRuleTypeVariantUrhsjb.AGGREGATION
    )
    # TODO: Handle 'response' of type UpdateConfiguredTableAssociationAnalysisRuleOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateConfiguredTableAssociationAnalysisRuleErrorBody
```

**Async**

```python
try:
    response = await async_client.analysisrule_api.update_configured_table_association_analysis_rule(
        "some example string", "some example string", AnalysisRuleTypeVariantUrhsjb.AGGREGATION
    )
    # TODO: Handle 'response' of type UpdateConfiguredTableAssociationAnalysisRuleOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateConfiguredTableAssociationAnalysisRuleErrorBody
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

**OnSuccess**: <code>[UpdateConfiguredTableAssociationAnalysisRuleOutput](amazon_clean_rooms/models/update_configured_table_association_analysis_rule_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[UpdateConfiguredTableAssociationAnalysisRuleErrorBody](amazon_clean_rooms/errors/update_configured_table_association_analysis_rule_error.py)&#93;</code>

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
<summary><code>def update_intermediate_table_analysis_rule(membership_identifier: str, intermediate_table_identifier: str, analysis_rule_type: AnalysisRuleTypeWithoutAggregationOrStr, *, body: MembershipsIntermediateTablesAnalysisRuleAnalysisRuleTypeRequest | MembershipsIntermediateTablesAnalysisRuleAnalysisRuleTypeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateIntermediateTableAnalysisRuleOutput</code></summary>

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
try:
    response = client.analysisrule_api.update_intermediate_table_analysis_rule(
        "some example string", "some example string", AnalysisRuleTypeWithoutAggregation.CUSTOM
    )
    # TODO: Handle 'response' of type UpdateIntermediateTableAnalysisRuleOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateIntermediateTableAnalysisRuleErrorBody
```

**Async**

```python
try:
    response = await async_client.analysisrule_api.update_intermediate_table_analysis_rule(
        "some example string", "some example string", AnalysisRuleTypeWithoutAggregation.CUSTOM
    )
    # TODO: Handle 'response' of type UpdateIntermediateTableAnalysisRuleOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateIntermediateTableAnalysisRuleErrorBody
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

**OnSuccess**: <code>[UpdateIntermediateTableAnalysisRuleOutput](amazon_clean_rooms/models/update_intermediate_table_analysis_rule_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[UpdateIntermediateTableAnalysisRuleErrorBody](amazon_clean_rooms/errors/update_intermediate_table_analysis_rule_error.py)&#93;</code>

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
<summary><code>def create_analysis_template(membership_identifier: str, *, body: MembershipsAnalysistemplatesRequest | MembershipsAnalysistemplatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateAnalysisTemplateOutput</code></summary>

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
try:
    response = client.analysistemplates.create_analysis_template("some example string")
    # TODO: Handle 'response' of type CreateAnalysisTemplateOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAnalysisTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.analysistemplates.create_analysis_template("some example string")
    # TODO: Handle 'response' of type CreateAnalysisTemplateOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAnalysisTemplateErrorBody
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

**OnSuccess**: <code>[CreateAnalysisTemplateOutput](amazon_clean_rooms/models/create_analysis_template_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[CreateAnalysisTemplateErrorBody](amazon_clean_rooms/errors/create_analysis_template_error.py)&#93;</code>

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
<summary><code>def delete_analysis_template(membership_identifier: str, analysis_template_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.analysistemplates.delete_analysis_template("some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAnalysisTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.analysistemplates.delete_analysis_template(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAnalysisTemplateErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[DeleteAnalysisTemplateErrorBody](amazon_clean_rooms/errors/delete_analysis_template_error.py)&#93;</code>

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
<summary><code>def get_analysis_template(membership_identifier: str, analysis_template_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> GetAnalysisTemplateOutput</code></summary>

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
try:
    response = client.analysistemplates.get_analysis_template("some example string", "some example string")
    # TODO: Handle 'response' of type GetAnalysisTemplateOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAnalysisTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.analysistemplates.get_analysis_template("some example string", "some example string")
    # TODO: Handle 'response' of type GetAnalysisTemplateOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAnalysisTemplateErrorBody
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

**OnSuccess**: <code>[GetAnalysisTemplateOutput](amazon_clean_rooms/models/get_analysis_template_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[GetAnalysisTemplateErrorBody](amazon_clean_rooms/errors/get_analysis_template_error.py)&#93;</code>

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
<summary><code>def get_collaboration_analysis_template(collaboration_identifier: str, analysis_template_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> GetCollaborationAnalysisTemplateOutput</code></summary>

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
try:
    response = client.analysistemplates.get_collaboration_analysis_template(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetCollaborationAnalysisTemplateOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCollaborationAnalysisTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.analysistemplates.get_collaboration_analysis_template(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetCollaborationAnalysisTemplateOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCollaborationAnalysisTemplateErrorBody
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

**OnSuccess**: <code>[GetCollaborationAnalysisTemplateOutput](amazon_clean_rooms/models/get_collaboration_analysis_template_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[GetCollaborationAnalysisTemplateErrorBody](amazon_clean_rooms/errors/get_collaboration_analysis_template_error.py)&#93;</code>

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
<summary><code>def list_analysis_templates(membership_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListAnalysisTemplatesOutput</code></summary>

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
try:
    response = client.analysistemplates.list_analysis_templates("some example string")
    # TODO: Handle 'response' of type ListAnalysisTemplatesOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAnalysisTemplatesErrorBody
```

**Async**

```python
try:
    response = await async_client.analysistemplates.list_analysis_templates("some example string")
    # TODO: Handle 'response' of type ListAnalysisTemplatesOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAnalysisTemplatesErrorBody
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

**OnSuccess**: <code>[ListAnalysisTemplatesOutput](amazon_clean_rooms/models/list_analysis_templates_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[ListAnalysisTemplatesErrorBody](amazon_clean_rooms/errors/list_analysis_templates_error.py)&#93;</code>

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
<summary><code>def list_collaboration_analysis_templates(collaboration_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListCollaborationAnalysisTemplatesOutput</code></summary>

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
try:
    response = client.analysistemplates.list_collaboration_analysis_templates("some example string")
    # TODO: Handle 'response' of type ListCollaborationAnalysisTemplatesOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCollaborationAnalysisTemplatesErrorBody
```

**Async**

```python
try:
    response = await async_client.analysistemplates.list_collaboration_analysis_templates("some example string")
    # TODO: Handle 'response' of type ListCollaborationAnalysisTemplatesOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCollaborationAnalysisTemplatesErrorBody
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

**OnSuccess**: <code>[ListCollaborationAnalysisTemplatesOutput](amazon_clean_rooms/models/list_collaboration_analysis_templates_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[ListCollaborationAnalysisTemplatesErrorBody](amazon_clean_rooms/errors/list_collaboration_analysis_templates_error.py)&#93;</code>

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
<summary><code>def update_analysis_template(membership_identifier: str, analysis_template_identifier: str, *, body: MembershipsAnalysistemplatesRequestUpdateAnalysisTemplate | MembershipsAnalysistemplatesRequestUpdateAnalysisTemplateDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateAnalysisTemplateOutput</code></summary>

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
try:
    response = client.analysistemplates.update_analysis_template("some example string", "some example string")
    # TODO: Handle 'response' of type UpdateAnalysisTemplateOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAnalysisTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.analysistemplates.update_analysis_template(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type UpdateAnalysisTemplateOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAnalysisTemplateErrorBody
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

**OnSuccess**: <code>[UpdateAnalysisTemplateOutput](amazon_clean_rooms/models/update_analysis_template_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[UpdateAnalysisTemplateErrorBody](amazon_clean_rooms/errors/update_analysis_template_error.py)&#93;</code>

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
<summary><code>def create_collaboration_change_request(collaboration_identifier: str, *, body: CollaborationsChangeRequestsRequest | CollaborationsChangeRequestsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateCollaborationChangeRequestOutput</code></summary>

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
try:
    response = client.changerequests.create_collaboration_change_request("some example string")
    # TODO: Handle 'response' of type CreateCollaborationChangeRequestOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCollaborationChangeRequestErrorBody
```

**Async**

```python
try:
    response = await async_client.changerequests.create_collaboration_change_request("some example string")
    # TODO: Handle 'response' of type CreateCollaborationChangeRequestOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCollaborationChangeRequestErrorBody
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

**OnSuccess**: <code>[CreateCollaborationChangeRequestOutput](amazon_clean_rooms/models/create_collaboration_change_request_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[CreateCollaborationChangeRequestErrorBody](amazon_clean_rooms/errors/create_collaboration_change_request_error.py)&#93;</code>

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
<summary><code>def get_collaboration_change_request(collaboration_identifier: str, change_request_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> GetCollaborationChangeRequestOutput</code></summary>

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
try:
    response = client.changerequests.get_collaboration_change_request("some example string", "some example string")
    # TODO: Handle 'response' of type GetCollaborationChangeRequestOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCollaborationChangeRequestErrorBody
```

**Async**

```python
try:
    response = await async_client.changerequests.get_collaboration_change_request(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetCollaborationChangeRequestOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCollaborationChangeRequestErrorBody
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

**OnSuccess**: <code>[GetCollaborationChangeRequestOutput](amazon_clean_rooms/models/get_collaboration_change_request_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[GetCollaborationChangeRequestErrorBody](amazon_clean_rooms/errors/get_collaboration_change_request_error.py)&#93;</code>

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
<summary><code>def list_collaboration_change_requests(collaboration_identifier: str, *, status: StatusListCollaborationChangeRequestsOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListCollaborationChangeRequestsOutput</code></summary>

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
try:
    response = client.changerequests.list_collaboration_change_requests("some example string")
    # TODO: Handle 'response' of type ListCollaborationChangeRequestsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCollaborationChangeRequestsErrorBody
```

**Async**

```python
try:
    response = await async_client.changerequests.list_collaboration_change_requests("some example string")
    # TODO: Handle 'response' of type ListCollaborationChangeRequestsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCollaborationChangeRequestsErrorBody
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

**OnSuccess**: <code>[ListCollaborationChangeRequestsOutput](amazon_clean_rooms/models/list_collaboration_change_requests_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[ListCollaborationChangeRequestsErrorBody](amazon_clean_rooms/errors/list_collaboration_change_requests_error.py)&#93;</code>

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
<summary><code>def update_collaboration_change_request(collaboration_identifier: str, change_request_identifier: str, *, body: CollaborationsChangeRequestsRequestUpdateCollaborationChangeRequest | CollaborationsChangeRequestsRequestUpdateCollaborationChangeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateCollaborationChangeRequestOutput</code></summary>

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
try:
    response = client.changerequests.update_collaboration_change_request("some example string", "some example string")
    # TODO: Handle 'response' of type UpdateCollaborationChangeRequestOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateCollaborationChangeRequestErrorBody
```

**Async**

```python
try:
    response = await async_client.changerequests.update_collaboration_change_request(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type UpdateCollaborationChangeRequestOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateCollaborationChangeRequestErrorBody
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

**OnSuccess**: <code>[UpdateCollaborationChangeRequestOutput](amazon_clean_rooms/models/update_collaboration_change_request_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[UpdateCollaborationChangeRequestErrorBody](amazon_clean_rooms/errors/update_collaboration_change_request_error.py)&#93;</code>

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
<summary><code>def create_collaboration(*, body: CollaborationsRequest | CollaborationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateCollaborationOutput</code></summary>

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
try:
    response = client.collaborations.create_collaboration()
    # TODO: Handle 'response' of type CreateCollaborationOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCollaborationErrorBody
```

**Async**

```python
try:
    response = await async_client.collaborations.create_collaboration()
    # TODO: Handle 'response' of type CreateCollaborationOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCollaborationErrorBody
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

**OnSuccess**: <code>[CreateCollaborationOutput](amazon_clean_rooms/models/create_collaboration_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[CreateCollaborationErrorBody](amazon_clean_rooms/errors/create_collaboration_error.py)&#93;</code>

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
<summary><code>def delete_collaboration(collaboration_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.collaborations.delete_collaboration("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCollaborationErrorBody
```

**Async**

```python
try:
    response = await async_client.collaborations.delete_collaboration("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCollaborationErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[DeleteCollaborationErrorBody](amazon_clean_rooms/errors/delete_collaboration_error.py)&#93;</code>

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
<summary><code>def get_collaboration(collaboration_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> GetCollaborationOutput</code></summary>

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
try:
    response = client.collaborations.get_collaboration("some example string")
    # TODO: Handle 'response' of type GetCollaborationOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCollaborationErrorBody
```

**Async**

```python
try:
    response = await async_client.collaborations.get_collaboration("some example string")
    # TODO: Handle 'response' of type GetCollaborationOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCollaborationErrorBody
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

**OnSuccess**: <code>[GetCollaborationOutput](amazon_clean_rooms/models/get_collaboration_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[GetCollaborationErrorBody](amazon_clean_rooms/errors/get_collaboration_error.py)&#93;</code>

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
<summary><code>def list_collaborations(*, next_token: str | None = None, max_results: int | None = None, member_status: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListCollaborationsOutput</code></summary>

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
try:
    response = client.collaborations.list_collaborations()
    # TODO: Handle 'response' of type ListCollaborationsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCollaborationsErrorBody
```

**Async**

```python
try:
    response = await async_client.collaborations.list_collaborations()
    # TODO: Handle 'response' of type ListCollaborationsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCollaborationsErrorBody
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

**OnSuccess**: <code>[ListCollaborationsOutput](amazon_clean_rooms/models/list_collaborations_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[ListCollaborationsErrorBody](amazon_clean_rooms/errors/list_collaborations_error.py)&#93;</code>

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
<summary><code>def update_collaboration(collaboration_identifier: str, *, body: CollaborationsRequestUpdateCollaboration | CollaborationsRequestUpdateCollaborationDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateCollaborationOutput</code></summary>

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
try:
    response = client.collaborations.update_collaboration("some example string")
    # TODO: Handle 'response' of type UpdateCollaborationOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateCollaborationErrorBody
```

**Async**

```python
try:
    response = await async_client.collaborations.update_collaboration("some example string")
    # TODO: Handle 'response' of type UpdateCollaborationOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateCollaborationErrorBody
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

**OnSuccess**: <code>[UpdateCollaborationOutput](amazon_clean_rooms/models/update_collaboration_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[UpdateCollaborationErrorBody](amazon_clean_rooms/errors/update_collaboration_error.py)&#93;</code>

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
<summary><code>def create_configured_table(*, body: ConfiguredTablesRequest | ConfiguredTablesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateConfiguredTableOutput</code></summary>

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
try:
    response = client.configured_tables.create_configured_table()
    # TODO: Handle 'response' of type CreateConfiguredTableOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateConfiguredTableErrorBody
```

**Async**

```python
try:
    response = await async_client.configured_tables.create_configured_table()
    # TODO: Handle 'response' of type CreateConfiguredTableOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateConfiguredTableErrorBody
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

**OnSuccess**: <code>[CreateConfiguredTableOutput](amazon_clean_rooms/models/create_configured_table_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[CreateConfiguredTableErrorBody](amazon_clean_rooms/errors/create_configured_table_error.py)&#93;</code>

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
<summary><code>def delete_configured_table(configured_table_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.configured_tables.delete_configured_table("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteConfiguredTableErrorBody
```

**Async**

```python
try:
    response = await async_client.configured_tables.delete_configured_table("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteConfiguredTableErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[DeleteConfiguredTableErrorBody](amazon_clean_rooms/errors/delete_configured_table_error.py)&#93;</code>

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
<summary><code>def get_configured_table(configured_table_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> GetConfiguredTableOutput</code></summary>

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
try:
    response = client.configured_tables.get_configured_table("some example string")
    # TODO: Handle 'response' of type GetConfiguredTableOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetConfiguredTableErrorBody
```

**Async**

```python
try:
    response = await async_client.configured_tables.get_configured_table("some example string")
    # TODO: Handle 'response' of type GetConfiguredTableOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetConfiguredTableErrorBody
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

**OnSuccess**: <code>[GetConfiguredTableOutput](amazon_clean_rooms/models/get_configured_table_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[GetConfiguredTableErrorBody](amazon_clean_rooms/errors/get_configured_table_error.py)&#93;</code>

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
<summary><code>def list_configured_tables(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListConfiguredTablesOutput</code></summary>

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
try:
    response = client.configured_tables.list_configured_tables()
    # TODO: Handle 'response' of type ListConfiguredTablesOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListConfiguredTablesErrorBody
```

**Async**

```python
try:
    response = await async_client.configured_tables.list_configured_tables()
    # TODO: Handle 'response' of type ListConfiguredTablesOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListConfiguredTablesErrorBody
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

**OnSuccess**: <code>[ListConfiguredTablesOutput](amazon_clean_rooms/models/list_configured_tables_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[ListConfiguredTablesErrorBody](amazon_clean_rooms/errors/list_configured_tables_error.py)&#93;</code>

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
<summary><code>def update_configured_table(configured_table_identifier: str, *, body: ConfiguredTablesRequestUpdateConfiguredTable | ConfiguredTablesRequestUpdateConfiguredTableDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateConfiguredTableOutput</code></summary>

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
try:
    response = client.configured_tables.update_configured_table("some example string")
    # TODO: Handle 'response' of type UpdateConfiguredTableOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateConfiguredTableErrorBody
```

**Async**

```python
try:
    response = await async_client.configured_tables.update_configured_table("some example string")
    # TODO: Handle 'response' of type UpdateConfiguredTableOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateConfiguredTableErrorBody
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

**OnSuccess**: <code>[UpdateConfiguredTableOutput](amazon_clean_rooms/models/update_configured_table_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[UpdateConfiguredTableErrorBody](amazon_clean_rooms/errors/update_configured_table_error.py)&#93;</code>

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
<summary><code>def create_configured_audience_model_association(membership_identifier: str, *, body: MembershipsConfiguredaudiencemodelassociationsRequest | MembershipsConfiguredaudiencemodelassociationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateConfiguredAudienceModelAssociationOutput</code></summary>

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
try:
    response = client.configuredaudiencemodelassociations.create_configured_audience_model_association(
        "some example string"
    )
    # TODO: Handle 'response' of type CreateConfiguredAudienceModelAssociationOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateConfiguredAudienceModelAssociationErrorBody
```

**Async**

```python
try:
    response = await async_client.configuredaudiencemodelassociations.create_configured_audience_model_association(
        "some example string"
    )
    # TODO: Handle 'response' of type CreateConfiguredAudienceModelAssociationOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateConfiguredAudienceModelAssociationErrorBody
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

**OnSuccess**: <code>[CreateConfiguredAudienceModelAssociationOutput](amazon_clean_rooms/models/create_configured_audience_model_association_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[CreateConfiguredAudienceModelAssociationErrorBody](amazon_clean_rooms/errors/create_configured_audience_model_association_error.py)&#93;</code>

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
<summary><code>def delete_configured_audience_model_association(configured_audience_model_association_identifier: str, membership_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.configuredaudiencemodelassociations.delete_configured_audience_model_association(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteConfiguredAudienceModelAssociationErrorBody
```

**Async**

```python
try:
    response = await async_client.configuredaudiencemodelassociations.delete_configured_audience_model_association(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteConfiguredAudienceModelAssociationErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[DeleteConfiguredAudienceModelAssociationErrorBody](amazon_clean_rooms/errors/delete_configured_audience_model_association_error.py)&#93;</code>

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
<summary><code>def get_collaboration_configured_audience_model_association(collaboration_identifier: str, configured_audience_model_association_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> GetCollaborationConfiguredAudienceModelAssociationOutput</code></summary>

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
try:
    response = client.configuredaudiencemodelassociations.get_collaboration_configured_audience_model_association(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetCollaborationConfiguredAudienceModelAssociationOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCollaborationConfiguredAudienceModelAssociationErrorBody
```

**Async**

```python
try:
    response = await async_client.configuredaudiencemodelassociations.get_collaboration_configured_audience_model_association(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetCollaborationConfiguredAudienceModelAssociationOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCollaborationConfiguredAudienceModelAssociationErrorBody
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

**OnSuccess**: <code>[GetCollaborationConfiguredAudienceModelAssociationOutput](amazon_clean_rooms/models/get_collaboration_configured_audience_model_association_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[GetCollaborationConfiguredAudienceModelAssociationErrorBody](amazon_clean_rooms/errors/get_collaboration_configured_audience_model_association_error.py)&#93;</code>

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
<summary><code>def get_configured_audience_model_association(configured_audience_model_association_identifier: str, membership_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> GetConfiguredAudienceModelAssociationOutput</code></summary>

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
try:
    response = client.configuredaudiencemodelassociations.get_configured_audience_model_association(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetConfiguredAudienceModelAssociationOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetConfiguredAudienceModelAssociationErrorBody
```

**Async**

```python
try:
    response = await async_client.configuredaudiencemodelassociations.get_configured_audience_model_association(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetConfiguredAudienceModelAssociationOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetConfiguredAudienceModelAssociationErrorBody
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

**OnSuccess**: <code>[GetConfiguredAudienceModelAssociationOutput](amazon_clean_rooms/models/get_configured_audience_model_association_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[GetConfiguredAudienceModelAssociationErrorBody](amazon_clean_rooms/errors/get_configured_audience_model_association_error.py)&#93;</code>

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
<summary><code>def list_collaboration_configured_audience_model_associations(collaboration_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListCollaborationConfiguredAudienceModelAssociationsOutput</code></summary>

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
try:
    response = client.configuredaudiencemodelassociations.list_collaboration_configured_audience_model_associations(
        "some example string"
    )
    # TODO: Handle 'response' of type ListCollaborationConfiguredAudienceModelAssociationsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCollaborationConfiguredAudienceModelAssociationsErrorBody
```

**Async**

```python
try:
    response = await async_client.configuredaudiencemodelassociations.list_collaboration_configured_audience_model_associations(
        "some example string"
    )
    # TODO: Handle 'response' of type ListCollaborationConfiguredAudienceModelAssociationsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCollaborationConfiguredAudienceModelAssociationsErrorBody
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

**OnSuccess**: <code>[ListCollaborationConfiguredAudienceModelAssociationsOutput](amazon_clean_rooms/models/list_collaboration_configured_audience_model_associations_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[ListCollaborationConfiguredAudienceModelAssociationsErrorBody](amazon_clean_rooms/errors/list_collaboration_configured_audience_model_associations_error.py)&#93;</code>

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
<summary><code>def list_configured_audience_model_associations(membership_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListConfiguredAudienceModelAssociationsOutput</code></summary>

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
try:
    response = client.configuredaudiencemodelassociations.list_configured_audience_model_associations(
        "some example string"
    )
    # TODO: Handle 'response' of type ListConfiguredAudienceModelAssociationsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListConfiguredAudienceModelAssociationsErrorBody
```

**Async**

```python
try:
    response = await async_client.configuredaudiencemodelassociations.list_configured_audience_model_associations(
        "some example string"
    )
    # TODO: Handle 'response' of type ListConfiguredAudienceModelAssociationsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListConfiguredAudienceModelAssociationsErrorBody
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

**OnSuccess**: <code>[ListConfiguredAudienceModelAssociationsOutput](amazon_clean_rooms/models/list_configured_audience_model_associations_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[ListConfiguredAudienceModelAssociationsErrorBody](amazon_clean_rooms/errors/list_configured_audience_model_associations_error.py)&#93;</code>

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
<summary><code>def update_configured_audience_model_association(configured_audience_model_association_identifier: str, membership_identifier: str, *, body: MembershipsConfiguredaudiencemodelassociationsRequestUpdateConfiguredAudienceModelAssociation | MembershipsConfiguredaudiencemodelassociationsRequestUpdateConfiguredAudienceModelAssociationDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateConfiguredAudienceModelAssociationOutput</code></summary>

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
try:
    response = client.configuredaudiencemodelassociations.update_configured_audience_model_association(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type UpdateConfiguredAudienceModelAssociationOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateConfiguredAudienceModelAssociationErrorBody
```

**Async**

```python
try:
    response = await async_client.configuredaudiencemodelassociations.update_configured_audience_model_association(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type UpdateConfiguredAudienceModelAssociationOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateConfiguredAudienceModelAssociationErrorBody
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

**OnSuccess**: <code>[UpdateConfiguredAudienceModelAssociationOutput](amazon_clean_rooms/models/update_configured_audience_model_association_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[UpdateConfiguredAudienceModelAssociationErrorBody](amazon_clean_rooms/errors/update_configured_audience_model_association_error.py)&#93;</code>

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
<summary><code>def create_configured_table_association(membership_identifier: str, *, body: MembershipsConfiguredTableAssociationsRequest | MembershipsConfiguredTableAssociationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateConfiguredTableAssociationOutput</code></summary>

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
try:
    response = client.configuredtableassociations.create_configured_table_association("some example string")
    # TODO: Handle 'response' of type CreateConfiguredTableAssociationOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateConfiguredTableAssociationErrorBody
```

**Async**

```python
try:
    response = await async_client.configuredtableassociations.create_configured_table_association("some example string")
    # TODO: Handle 'response' of type CreateConfiguredTableAssociationOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateConfiguredTableAssociationErrorBody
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

**OnSuccess**: <code>[CreateConfiguredTableAssociationOutput](amazon_clean_rooms/models/create_configured_table_association_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[CreateConfiguredTableAssociationErrorBody](amazon_clean_rooms/errors/create_configured_table_association_error.py)&#93;</code>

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
<summary><code>def delete_configured_table_association(configured_table_association_identifier: str, membership_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.configuredtableassociations.delete_configured_table_association(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteConfiguredTableAssociationErrorBody
```

**Async**

```python
try:
    response = await async_client.configuredtableassociations.delete_configured_table_association(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteConfiguredTableAssociationErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[DeleteConfiguredTableAssociationErrorBody](amazon_clean_rooms/errors/delete_configured_table_association_error.py)&#93;</code>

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
<summary><code>def get_configured_table_association(configured_table_association_identifier: str, membership_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> GetConfiguredTableAssociationOutput</code></summary>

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
try:
    response = client.configuredtableassociations.get_configured_table_association(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetConfiguredTableAssociationOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetConfiguredTableAssociationErrorBody
```

**Async**

```python
try:
    response = await async_client.configuredtableassociations.get_configured_table_association(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetConfiguredTableAssociationOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetConfiguredTableAssociationErrorBody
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

**OnSuccess**: <code>[GetConfiguredTableAssociationOutput](amazon_clean_rooms/models/get_configured_table_association_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[GetConfiguredTableAssociationErrorBody](amazon_clean_rooms/errors/get_configured_table_association_error.py)&#93;</code>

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
<summary><code>def list_configured_table_associations(membership_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListConfiguredTableAssociationsOutput</code></summary>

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
try:
    response = client.configuredtableassociations.list_configured_table_associations("some example string")
    # TODO: Handle 'response' of type ListConfiguredTableAssociationsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListConfiguredTableAssociationsErrorBody
```

**Async**

```python
try:
    response = await async_client.configuredtableassociations.list_configured_table_associations("some example string")
    # TODO: Handle 'response' of type ListConfiguredTableAssociationsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListConfiguredTableAssociationsErrorBody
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

**OnSuccess**: <code>[ListConfiguredTableAssociationsOutput](amazon_clean_rooms/models/list_configured_table_associations_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[ListConfiguredTableAssociationsErrorBody](amazon_clean_rooms/errors/list_configured_table_associations_error.py)&#93;</code>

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
<summary><code>def update_configured_table_association(configured_table_association_identifier: str, membership_identifier: str, *, body: MembershipsConfiguredTableAssociationsRequestUpdateConfiguredTableAssociation | MembershipsConfiguredTableAssociationsRequestUpdateConfiguredTableAssociationDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateConfiguredTableAssociationOutput</code></summary>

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
try:
    response = client.configuredtableassociations.update_configured_table_association(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type UpdateConfiguredTableAssociationOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateConfiguredTableAssociationErrorBody
```

**Async**

```python
try:
    response = await async_client.configuredtableassociations.update_configured_table_association(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type UpdateConfiguredTableAssociationOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateConfiguredTableAssociationErrorBody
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

**OnSuccess**: <code>[UpdateConfiguredTableAssociationOutput](amazon_clean_rooms/models/update_configured_table_association_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[UpdateConfiguredTableAssociationErrorBody](amazon_clean_rooms/errors/update_configured_table_association_error.py)&#93;</code>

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
<summary><code>def create_id_mapping_table(membership_identifier: str, *, body: MembershipsIdmappingtablesRequest | MembershipsIdmappingtablesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateIdMappingTableOutput</code></summary>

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
try:
    response = client.idmappingtables.create_id_mapping_table("some example string")
    # TODO: Handle 'response' of type CreateIdMappingTableOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateIdMappingTableErrorBody
```

**Async**

```python
try:
    response = await async_client.idmappingtables.create_id_mapping_table("some example string")
    # TODO: Handle 'response' of type CreateIdMappingTableOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateIdMappingTableErrorBody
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

**OnSuccess**: <code>[CreateIdMappingTableOutput](amazon_clean_rooms/models/create_id_mapping_table_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[CreateIdMappingTableErrorBody](amazon_clean_rooms/errors/create_id_mapping_table_error.py)&#93;</code>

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
<summary><code>def delete_id_mapping_table(id_mapping_table_identifier: str, membership_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.idmappingtables.delete_id_mapping_table("some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteIdMappingTableErrorBody
```

**Async**

```python
try:
    response = await async_client.idmappingtables.delete_id_mapping_table("some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteIdMappingTableErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[DeleteIdMappingTableErrorBody](amazon_clean_rooms/errors/delete_id_mapping_table_error.py)&#93;</code>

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
<summary><code>def get_id_mapping_table(id_mapping_table_identifier: str, membership_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> GetIdMappingTableOutput</code></summary>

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
try:
    response = client.idmappingtables.get_id_mapping_table("some example string", "some example string")
    # TODO: Handle 'response' of type GetIdMappingTableOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIdMappingTableErrorBody
```

**Async**

```python
try:
    response = await async_client.idmappingtables.get_id_mapping_table("some example string", "some example string")
    # TODO: Handle 'response' of type GetIdMappingTableOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIdMappingTableErrorBody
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

**OnSuccess**: <code>[GetIdMappingTableOutput](amazon_clean_rooms/models/get_id_mapping_table_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[GetIdMappingTableErrorBody](amazon_clean_rooms/errors/get_id_mapping_table_error.py)&#93;</code>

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
<summary><code>def list_id_mapping_tables(membership_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListIdMappingTablesOutput</code></summary>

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
try:
    response = client.idmappingtables.list_id_mapping_tables("some example string")
    # TODO: Handle 'response' of type ListIdMappingTablesOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListIdMappingTablesErrorBody
```

**Async**

```python
try:
    response = await async_client.idmappingtables.list_id_mapping_tables("some example string")
    # TODO: Handle 'response' of type ListIdMappingTablesOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListIdMappingTablesErrorBody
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

**OnSuccess**: <code>[ListIdMappingTablesOutput](amazon_clean_rooms/models/list_id_mapping_tables_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[ListIdMappingTablesErrorBody](amazon_clean_rooms/errors/list_id_mapping_tables_error.py)&#93;</code>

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
<summary><code>def update_id_mapping_table(id_mapping_table_identifier: str, membership_identifier: str, *, body: MembershipsIdmappingtablesRequestUpdateIdMappingTable | MembershipsIdmappingtablesRequestUpdateIdMappingTableDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateIdMappingTableOutput</code></summary>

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
try:
    response = client.idmappingtables.update_id_mapping_table("some example string", "some example string")
    # TODO: Handle 'response' of type UpdateIdMappingTableOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateIdMappingTableErrorBody
```

**Async**

```python
try:
    response = await async_client.idmappingtables.update_id_mapping_table("some example string", "some example string")
    # TODO: Handle 'response' of type UpdateIdMappingTableOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateIdMappingTableErrorBody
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

**OnSuccess**: <code>[UpdateIdMappingTableOutput](amazon_clean_rooms/models/update_id_mapping_table_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[UpdateIdMappingTableErrorBody](amazon_clean_rooms/errors/update_id_mapping_table_error.py)&#93;</code>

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
<summary><code>def create_id_namespace_association(membership_identifier: str, *, body: MembershipsIdnamespaceassociationsRequest | MembershipsIdnamespaceassociationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateIdNamespaceAssociationOutput</code></summary>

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
try:
    response = client.idnamespaceassociations.create_id_namespace_association("some example string")
    # TODO: Handle 'response' of type CreateIdNamespaceAssociationOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateIdNamespaceAssociationErrorBody
```

**Async**

```python
try:
    response = await async_client.idnamespaceassociations.create_id_namespace_association("some example string")
    # TODO: Handle 'response' of type CreateIdNamespaceAssociationOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateIdNamespaceAssociationErrorBody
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

**OnSuccess**: <code>[CreateIdNamespaceAssociationOutput](amazon_clean_rooms/models/create_id_namespace_association_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[CreateIdNamespaceAssociationErrorBody](amazon_clean_rooms/errors/create_id_namespace_association_error.py)&#93;</code>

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
<summary><code>def delete_id_namespace_association(id_namespace_association_identifier: str, membership_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.idnamespaceassociations.delete_id_namespace_association(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteIdNamespaceAssociationErrorBody
```

**Async**

```python
try:
    response = await async_client.idnamespaceassociations.delete_id_namespace_association(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteIdNamespaceAssociationErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[DeleteIdNamespaceAssociationErrorBody](amazon_clean_rooms/errors/delete_id_namespace_association_error.py)&#93;</code>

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
<summary><code>def get_collaboration_id_namespace_association(collaboration_identifier: str, id_namespace_association_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> GetCollaborationIdNamespaceAssociationOutput</code></summary>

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
try:
    response = client.idnamespaceassociations.get_collaboration_id_namespace_association(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetCollaborationIdNamespaceAssociationOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCollaborationIdNamespaceAssociationErrorBody
```

**Async**

```python
try:
    response = await async_client.idnamespaceassociations.get_collaboration_id_namespace_association(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetCollaborationIdNamespaceAssociationOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCollaborationIdNamespaceAssociationErrorBody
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

**OnSuccess**: <code>[GetCollaborationIdNamespaceAssociationOutput](amazon_clean_rooms/models/get_collaboration_id_namespace_association_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[GetCollaborationIdNamespaceAssociationErrorBody](amazon_clean_rooms/errors/get_collaboration_id_namespace_association_error.py)&#93;</code>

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
<summary><code>def get_id_namespace_association(id_namespace_association_identifier: str, membership_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> GetIdNamespaceAssociationOutput</code></summary>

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
try:
    response = client.idnamespaceassociations.get_id_namespace_association("some example string", "some example string")
    # TODO: Handle 'response' of type GetIdNamespaceAssociationOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIdNamespaceAssociationErrorBody
```

**Async**

```python
try:
    response = await async_client.idnamespaceassociations.get_id_namespace_association(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetIdNamespaceAssociationOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIdNamespaceAssociationErrorBody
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

**OnSuccess**: <code>[GetIdNamespaceAssociationOutput](amazon_clean_rooms/models/get_id_namespace_association_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[GetIdNamespaceAssociationErrorBody](amazon_clean_rooms/errors/get_id_namespace_association_error.py)&#93;</code>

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
<summary><code>def list_collaboration_id_namespace_associations(collaboration_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListCollaborationIdNamespaceAssociationsOutput</code></summary>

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
try:
    response = client.idnamespaceassociations.list_collaboration_id_namespace_associations("some example string")
    # TODO: Handle 'response' of type ListCollaborationIdNamespaceAssociationsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCollaborationIdNamespaceAssociationsErrorBody
```

**Async**

```python
try:
    response = await async_client.idnamespaceassociations.list_collaboration_id_namespace_associations(
        "some example string"
    )
    # TODO: Handle 'response' of type ListCollaborationIdNamespaceAssociationsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCollaborationIdNamespaceAssociationsErrorBody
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

**OnSuccess**: <code>[ListCollaborationIdNamespaceAssociationsOutput](amazon_clean_rooms/models/list_collaboration_id_namespace_associations_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[ListCollaborationIdNamespaceAssociationsErrorBody](amazon_clean_rooms/errors/list_collaboration_id_namespace_associations_error.py)&#93;</code>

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
<summary><code>def list_id_namespace_associations(membership_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListIdNamespaceAssociationsOutput</code></summary>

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
try:
    response = client.idnamespaceassociations.list_id_namespace_associations("some example string")
    # TODO: Handle 'response' of type ListIdNamespaceAssociationsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListIdNamespaceAssociationsErrorBody
```

**Async**

```python
try:
    response = await async_client.idnamespaceassociations.list_id_namespace_associations("some example string")
    # TODO: Handle 'response' of type ListIdNamespaceAssociationsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListIdNamespaceAssociationsErrorBody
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

**OnSuccess**: <code>[ListIdNamespaceAssociationsOutput](amazon_clean_rooms/models/list_id_namespace_associations_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[ListIdNamespaceAssociationsErrorBody](amazon_clean_rooms/errors/list_id_namespace_associations_error.py)&#93;</code>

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
<summary><code>def update_id_namespace_association(id_namespace_association_identifier: str, membership_identifier: str, *, body: MembershipsIdnamespaceassociationsRequestUpdateIdNamespaceAssociation | MembershipsIdnamespaceassociationsRequestUpdateIdNamespaceAssociationDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateIdNamespaceAssociationOutput</code></summary>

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
try:
    response = client.idnamespaceassociations.update_id_namespace_association(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type UpdateIdNamespaceAssociationOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateIdNamespaceAssociationErrorBody
```

**Async**

```python
try:
    response = await async_client.idnamespaceassociations.update_id_namespace_association(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type UpdateIdNamespaceAssociationOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateIdNamespaceAssociationErrorBody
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

**OnSuccess**: <code>[UpdateIdNamespaceAssociationOutput](amazon_clean_rooms/models/update_id_namespace_association_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[UpdateIdNamespaceAssociationErrorBody](amazon_clean_rooms/errors/update_id_namespace_association_error.py)&#93;</code>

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
<summary><code>def create_intermediate_table(membership_identifier: str, *, body: MembershipsIntermediateTablesRequest | MembershipsIntermediateTablesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateIntermediateTableOutput</code></summary>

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
try:
    response = client.intermediatetables.create_intermediate_table("some example string")
    # TODO: Handle 'response' of type CreateIntermediateTableOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateIntermediateTableErrorBody
```

**Async**

```python
try:
    response = await async_client.intermediatetables.create_intermediate_table("some example string")
    # TODO: Handle 'response' of type CreateIntermediateTableOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateIntermediateTableErrorBody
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

**OnSuccess**: <code>[CreateIntermediateTableOutput](amazon_clean_rooms/models/create_intermediate_table_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[CreateIntermediateTableErrorBody](amazon_clean_rooms/errors/create_intermediate_table_error.py)&#93;</code>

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
<summary><code>def delete_intermediate_table(membership_identifier: str, intermediate_table_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.intermediatetables.delete_intermediate_table("some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteIntermediateTableErrorBody
```

**Async**

```python
try:
    response = await async_client.intermediatetables.delete_intermediate_table(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteIntermediateTableErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[DeleteIntermediateTableErrorBody](amazon_clean_rooms/errors/delete_intermediate_table_error.py)&#93;</code>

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
<summary><code>def get_intermediate_table(intermediate_table_identifier: str, membership_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> GetIntermediateTableOutput</code></summary>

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
try:
    response = client.intermediatetables.get_intermediate_table("some example string", "some example string")
    # TODO: Handle 'response' of type GetIntermediateTableOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIntermediateTableErrorBody
```

**Async**

```python
try:
    response = await async_client.intermediatetables.get_intermediate_table(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetIntermediateTableOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIntermediateTableErrorBody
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

**OnSuccess**: <code>[GetIntermediateTableOutput](amazon_clean_rooms/models/get_intermediate_table_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[GetIntermediateTableErrorBody](amazon_clean_rooms/errors/get_intermediate_table_error.py)&#93;</code>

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
<summary><code>def list_intermediate_tables(membership_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListIntermediateTablesOutput</code></summary>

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
try:
    response = client.intermediatetables.list_intermediate_tables("some example string")
    # TODO: Handle 'response' of type ListIntermediateTablesOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListIntermediateTablesErrorBody
```

**Async**

```python
try:
    response = await async_client.intermediatetables.list_intermediate_tables("some example string")
    # TODO: Handle 'response' of type ListIntermediateTablesOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListIntermediateTablesErrorBody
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

**OnSuccess**: <code>[ListIntermediateTablesOutput](amazon_clean_rooms/models/list_intermediate_tables_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[ListIntermediateTablesErrorBody](amazon_clean_rooms/errors/list_intermediate_tables_error.py)&#93;</code>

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
<summary><code>def update_intermediate_table(intermediate_table_identifier: str, membership_identifier: str, *, body: MembershipsIntermediateTablesRequestUpdateIntermediateTable | MembershipsIntermediateTablesRequestUpdateIntermediateTableDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateIntermediateTableOutput</code></summary>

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
try:
    response = client.intermediatetables.update_intermediate_table("some example string", "some example string")
    # TODO: Handle 'response' of type UpdateIntermediateTableOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateIntermediateTableErrorBody
```

**Async**

```python
try:
    response = await async_client.intermediatetables.update_intermediate_table(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type UpdateIntermediateTableOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateIntermediateTableErrorBody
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

**OnSuccess**: <code>[UpdateIntermediateTableOutput](amazon_clean_rooms/models/update_intermediate_table_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[UpdateIntermediateTableErrorBody](amazon_clean_rooms/errors/update_intermediate_table_error.py)&#93;</code>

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
<summary><code>def create_membership(*, body: MembershipsRequest | MembershipsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateMembershipOutput</code></summary>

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
try:
    response = client.memberships.create_membership()
    # TODO: Handle 'response' of type CreateMembershipOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateMembershipErrorBody
```

**Async**

```python
try:
    response = await async_client.memberships.create_membership()
    # TODO: Handle 'response' of type CreateMembershipOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateMembershipErrorBody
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

**OnSuccess**: <code>[CreateMembershipOutput](amazon_clean_rooms/models/create_membership_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[CreateMembershipErrorBody](amazon_clean_rooms/errors/create_membership_error.py)&#93;</code>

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
<summary><code>def delete_membership(membership_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.memberships.delete_membership("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteMembershipErrorBody
```

**Async**

```python
try:
    response = await async_client.memberships.delete_membership("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteMembershipErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[DeleteMembershipErrorBody](amazon_clean_rooms/errors/delete_membership_error.py)&#93;</code>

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
<summary><code>def get_membership(membership_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> GetMembershipOutput</code></summary>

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
try:
    response = client.memberships.get_membership("some example string")
    # TODO: Handle 'response' of type GetMembershipOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMembershipErrorBody
```

**Async**

```python
try:
    response = await async_client.memberships.get_membership("some example string")
    # TODO: Handle 'response' of type GetMembershipOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMembershipErrorBody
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

**OnSuccess**: <code>[GetMembershipOutput](amazon_clean_rooms/models/get_membership_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[GetMembershipErrorBody](amazon_clean_rooms/errors/get_membership_error.py)&#93;</code>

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
<summary><code>def list_memberships(*, next_token: str | None = None, max_results: int | None = None, status: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListMembershipsOutput</code></summary>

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
try:
    response = client.memberships.list_memberships()
    # TODO: Handle 'response' of type ListMembershipsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListMembershipsErrorBody
```

**Async**

```python
try:
    response = await async_client.memberships.list_memberships()
    # TODO: Handle 'response' of type ListMembershipsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListMembershipsErrorBody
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

**OnSuccess**: <code>[ListMembershipsOutput](amazon_clean_rooms/models/list_memberships_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[ListMembershipsErrorBody](amazon_clean_rooms/errors/list_memberships_error.py)&#93;</code>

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
<summary><code>def update_membership(membership_identifier: str, *, body: MembershipsRequestUpdateMembership | MembershipsRequestUpdateMembershipDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateMembershipOutput</code></summary>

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
try:
    response = client.memberships.update_membership("some example string")
    # TODO: Handle 'response' of type UpdateMembershipOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateMembershipErrorBody
```

**Async**

```python
try:
    response = await async_client.memberships.update_membership("some example string")
    # TODO: Handle 'response' of type UpdateMembershipOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateMembershipErrorBody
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

**OnSuccess**: <code>[UpdateMembershipOutput](amazon_clean_rooms/models/update_membership_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[UpdateMembershipErrorBody](amazon_clean_rooms/errors/update_membership_error.py)&#93;</code>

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
<summary><code>def batch_get_collaboration_analysis_template(collaboration_identifier: str, *, body: CollaborationsBatchAnalysistemplatesRequest | CollaborationsBatchAnalysistemplatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchGetCollaborationAnalysisTemplateOutput</code></summary>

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
try:
    response = client.operations.batch_get_collaboration_analysis_template("some example string")
    # TODO: Handle 'response' of type BatchGetCollaborationAnalysisTemplateOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetCollaborationAnalysisTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.batch_get_collaboration_analysis_template("some example string")
    # TODO: Handle 'response' of type BatchGetCollaborationAnalysisTemplateOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetCollaborationAnalysisTemplateErrorBody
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

**OnSuccess**: <code>[BatchGetCollaborationAnalysisTemplateOutput](amazon_clean_rooms/models/batch_get_collaboration_analysis_template_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[BatchGetCollaborationAnalysisTemplateErrorBody](amazon_clean_rooms/errors/batch_get_collaboration_analysis_template_error.py)&#93;</code>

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
<summary><code>def batch_get_schema(collaboration_identifier: str, *, body: CollaborationsBatchSchemaRequest | CollaborationsBatchSchemaRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchGetSchemaOutput</code></summary>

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
try:
    response = client.operations.batch_get_schema("some example string")
    # TODO: Handle 'response' of type BatchGetSchemaOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetSchemaErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.batch_get_schema("some example string")
    # TODO: Handle 'response' of type BatchGetSchemaOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetSchemaErrorBody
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

**OnSuccess**: <code>[BatchGetSchemaOutput](amazon_clean_rooms/models/batch_get_schema_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[BatchGetSchemaErrorBody](amazon_clean_rooms/errors/batch_get_schema_error.py)&#93;</code>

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
<summary><code>def batch_get_schema_analysis_rule(collaboration_identifier: str, *, body: CollaborationsBatchSchemaAnalysisRuleRequest | CollaborationsBatchSchemaAnalysisRuleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchGetSchemaAnalysisRuleOutput</code></summary>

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
try:
    response = client.operations.batch_get_schema_analysis_rule("some example string")
    # TODO: Handle 'response' of type BatchGetSchemaAnalysisRuleOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetSchemaAnalysisRuleErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.batch_get_schema_analysis_rule("some example string")
    # TODO: Handle 'response' of type BatchGetSchemaAnalysisRuleOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetSchemaAnalysisRuleErrorBody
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

**OnSuccess**: <code>[BatchGetSchemaAnalysisRuleOutput](amazon_clean_rooms/models/batch_get_schema_analysis_rule_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[BatchGetSchemaAnalysisRuleErrorBody](amazon_clean_rooms/errors/batch_get_schema_analysis_rule_error.py)&#93;</code>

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
<summary><code>def delete_member(collaboration_identifier: str, account_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.operations.delete_member("some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteMemberErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.delete_member("some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteMemberErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[DeleteMemberErrorBody](amazon_clean_rooms/errors/delete_member_error.py)&#93;</code>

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
<summary><code>def disallow_intermediate_table(membership_identifier: str, *, body: MembershipsDisallowIntermediateTableRequest | MembershipsDisallowIntermediateTableRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.operations.disallow_intermediate_table("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisallowIntermediateTableErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.disallow_intermediate_table("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisallowIntermediateTableErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[DisallowIntermediateTableErrorBody](amazon_clean_rooms/errors/disallow_intermediate_table_error.py)&#93;</code>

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
<summary><code>def get_schema(collaboration_identifier: str, name: str, *, request_options: RequestOptionsOrDict | None = None) -> GetSchemaOutput</code></summary>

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
try:
    response = client.operations.get_schema("some example string", "some example string")
    # TODO: Handle 'response' of type GetSchemaOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSchemaErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_schema("some example string", "some example string")
    # TODO: Handle 'response' of type GetSchemaOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSchemaErrorBody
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

**OnSuccess**: <code>[GetSchemaOutput](amazon_clean_rooms/models/get_schema_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[GetSchemaErrorBody](amazon_clean_rooms/errors/get_schema_error.py)&#93;</code>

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
<summary><code>def list_collaboration_privacy_budgets(collaboration_identifier: str, privacy_budget_type: PrivacyBudgetTypeOrStr, *, max_results: int | None = None, next_token: str | None = None, access_budget_resource_arn: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListCollaborationPrivacyBudgetsOutput</code></summary>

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
try:
    response = client.operations.list_collaboration_privacy_budgets(
        "some example string", PrivacyBudgetType.DIFFERENTIAL_PRIVACY
    )
    # TODO: Handle 'response' of type ListCollaborationPrivacyBudgetsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCollaborationPrivacyBudgetsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_collaboration_privacy_budgets(
        "some example string", PrivacyBudgetType.DIFFERENTIAL_PRIVACY
    )
    # TODO: Handle 'response' of type ListCollaborationPrivacyBudgetsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCollaborationPrivacyBudgetsErrorBody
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

**OnSuccess**: <code>[ListCollaborationPrivacyBudgetsOutput](amazon_clean_rooms/models/list_collaboration_privacy_budgets_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[ListCollaborationPrivacyBudgetsErrorBody](amazon_clean_rooms/errors/list_collaboration_privacy_budgets_error.py)&#93;</code>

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
<summary><code>def list_intermediate_table_versions(membership_identifier: str, intermediate_table_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListIntermediateTableVersionsOutput</code></summary>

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
try:
    response = client.operations.list_intermediate_table_versions("some example string", "some example string")
    # TODO: Handle 'response' of type ListIntermediateTableVersionsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListIntermediateTableVersionsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_intermediate_table_versions(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type ListIntermediateTableVersionsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListIntermediateTableVersionsErrorBody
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

**OnSuccess**: <code>[ListIntermediateTableVersionsOutput](amazon_clean_rooms/models/list_intermediate_table_versions_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[ListIntermediateTableVersionsErrorBody](amazon_clean_rooms/errors/list_intermediate_table_versions_error.py)&#93;</code>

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
<summary><code>def list_members(collaboration_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListMembersOutput</code></summary>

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
try:
    response = client.operations.list_members("some example string")
    # TODO: Handle 'response' of type ListMembersOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListMembersErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_members("some example string")
    # TODO: Handle 'response' of type ListMembersOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListMembersErrorBody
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

**OnSuccess**: <code>[ListMembersOutput](amazon_clean_rooms/models/list_members_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[ListMembersErrorBody](amazon_clean_rooms/errors/list_members_error.py)&#93;</code>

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
<summary><code>def list_privacy_budgets(membership_identifier: str, privacy_budget_type: PrivacyBudgetTypeOrStr, *, next_token: str | None = None, max_results: int | None = None, access_budget_resource_arn: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListPrivacyBudgetsOutput</code></summary>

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
try:
    response = client.operations.list_privacy_budgets("some example string", PrivacyBudgetType.DIFFERENTIAL_PRIVACY)
    # TODO: Handle 'response' of type ListPrivacyBudgetsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPrivacyBudgetsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_privacy_budgets(
        "some example string", PrivacyBudgetType.DIFFERENTIAL_PRIVACY
    )
    # TODO: Handle 'response' of type ListPrivacyBudgetsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPrivacyBudgetsErrorBody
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

**OnSuccess**: <code>[ListPrivacyBudgetsOutput](amazon_clean_rooms/models/list_privacy_budgets_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[ListPrivacyBudgetsErrorBody](amazon_clean_rooms/errors/list_privacy_budgets_error.py)&#93;</code>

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
<summary><code>def list_schemas(collaboration_identifier: str, *, schema_type: SchemaTypeOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListSchemasOutput</code></summary>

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
try:
    response = client.operations.list_schemas("some example string")
    # TODO: Handle 'response' of type ListSchemasOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSchemasErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_schemas("some example string")
    # TODO: Handle 'response' of type ListSchemasOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSchemasErrorBody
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

**OnSuccess**: <code>[ListSchemasOutput](amazon_clean_rooms/models/list_schemas_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[ListSchemasErrorBody](amazon_clean_rooms/errors/list_schemas_error.py)&#93;</code>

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
<summary><code>def populate_id_mapping_table(id_mapping_table_identifier: str, membership_identifier: str, *, body: MembershipsIdmappingtablesPopulateRequest | MembershipsIdmappingtablesPopulateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> PopulateIdMappingTableOutput</code></summary>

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
try:
    response = client.operations.populate_id_mapping_table("some example string", "some example string")
    # TODO: Handle 'response' of type PopulateIdMappingTableOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PopulateIdMappingTableErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.populate_id_mapping_table("some example string", "some example string")
    # TODO: Handle 'response' of type PopulateIdMappingTableOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PopulateIdMappingTableErrorBody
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

**OnSuccess**: <code>[PopulateIdMappingTableOutput](amazon_clean_rooms/models/populate_id_mapping_table_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[PopulateIdMappingTableErrorBody](amazon_clean_rooms/errors/populate_id_mapping_table_error.py)&#93;</code>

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
<summary><code>def populate_intermediate_table(intermediate_table_identifier: str, membership_identifier: str, *, body: MembershipsIntermediateTablesPopulateRequest | MembershipsIntermediateTablesPopulateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> PopulateIntermediateTableOutput</code></summary>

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
try:
    response = client.operations.populate_intermediate_table("some example string", "some example string")
    # TODO: Handle 'response' of type PopulateIntermediateTableOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PopulateIntermediateTableErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.populate_intermediate_table("some example string", "some example string")
    # TODO: Handle 'response' of type PopulateIntermediateTableOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PopulateIntermediateTableErrorBody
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

**OnSuccess**: <code>[PopulateIntermediateTableOutput](amazon_clean_rooms/models/populate_intermediate_table_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[PopulateIntermediateTableErrorBody](amazon_clean_rooms/errors/populate_intermediate_table_error.py)&#93;</code>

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
<summary><code>def preview_privacy_impact(membership_identifier: str, *, body: MembershipsPreviewprivacyimpactRequest | MembershipsPreviewprivacyimpactRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> PreviewPrivacyImpactOutput</code></summary>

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
try:
    response = client.operations.preview_privacy_impact("some example string")
    # TODO: Handle 'response' of type PreviewPrivacyImpactOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PreviewPrivacyImpactErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.preview_privacy_impact("some example string")
    # TODO: Handle 'response' of type PreviewPrivacyImpactOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PreviewPrivacyImpactErrorBody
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

**OnSuccess**: <code>[PreviewPrivacyImpactOutput](amazon_clean_rooms/models/preview_privacy_impact_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[PreviewPrivacyImpactErrorBody](amazon_clean_rooms/errors/preview_privacy_impact_error.py)&#93;</code>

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
<summary><code>def create_privacy_budget_template(membership_identifier: str, *, body: MembershipsPrivacybudgettemplatesRequest | MembershipsPrivacybudgettemplatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreatePrivacyBudgetTemplateOutput</code></summary>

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
try:
    response = client.privacybudgettemplates.create_privacy_budget_template("some example string")
    # TODO: Handle 'response' of type CreatePrivacyBudgetTemplateOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreatePrivacyBudgetTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.privacybudgettemplates.create_privacy_budget_template("some example string")
    # TODO: Handle 'response' of type CreatePrivacyBudgetTemplateOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreatePrivacyBudgetTemplateErrorBody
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

**OnSuccess**: <code>[CreatePrivacyBudgetTemplateOutput](amazon_clean_rooms/models/create_privacy_budget_template_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[CreatePrivacyBudgetTemplateErrorBody](amazon_clean_rooms/errors/create_privacy_budget_template_error.py)&#93;</code>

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
<summary><code>def delete_privacy_budget_template(membership_identifier: str, privacy_budget_template_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.privacybudgettemplates.delete_privacy_budget_template(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePrivacyBudgetTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.privacybudgettemplates.delete_privacy_budget_template(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePrivacyBudgetTemplateErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[DeletePrivacyBudgetTemplateErrorBody](amazon_clean_rooms/errors/delete_privacy_budget_template_error.py)&#93;</code>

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
<summary><code>def get_collaboration_privacy_budget_template(collaboration_identifier: str, privacy_budget_template_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> GetCollaborationPrivacyBudgetTemplateOutput</code></summary>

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
try:
    response = client.privacybudgettemplates.get_collaboration_privacy_budget_template(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetCollaborationPrivacyBudgetTemplateOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCollaborationPrivacyBudgetTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.privacybudgettemplates.get_collaboration_privacy_budget_template(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetCollaborationPrivacyBudgetTemplateOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCollaborationPrivacyBudgetTemplateErrorBody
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

**OnSuccess**: <code>[GetCollaborationPrivacyBudgetTemplateOutput](amazon_clean_rooms/models/get_collaboration_privacy_budget_template_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[GetCollaborationPrivacyBudgetTemplateErrorBody](amazon_clean_rooms/errors/get_collaboration_privacy_budget_template_error.py)&#93;</code>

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
<summary><code>def get_privacy_budget_template(membership_identifier: str, privacy_budget_template_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> GetPrivacyBudgetTemplateOutput</code></summary>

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
try:
    response = client.privacybudgettemplates.get_privacy_budget_template("some example string", "some example string")
    # TODO: Handle 'response' of type GetPrivacyBudgetTemplateOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPrivacyBudgetTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.privacybudgettemplates.get_privacy_budget_template(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetPrivacyBudgetTemplateOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPrivacyBudgetTemplateErrorBody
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

**OnSuccess**: <code>[GetPrivacyBudgetTemplateOutput](amazon_clean_rooms/models/get_privacy_budget_template_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[GetPrivacyBudgetTemplateErrorBody](amazon_clean_rooms/errors/get_privacy_budget_template_error.py)&#93;</code>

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
<summary><code>def list_collaboration_privacy_budget_templates(collaboration_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListCollaborationPrivacyBudgetTemplatesOutput</code></summary>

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
try:
    response = client.privacybudgettemplates.list_collaboration_privacy_budget_templates("some example string")
    # TODO: Handle 'response' of type ListCollaborationPrivacyBudgetTemplatesOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCollaborationPrivacyBudgetTemplatesErrorBody
```

**Async**

```python
try:
    response = await async_client.privacybudgettemplates.list_collaboration_privacy_budget_templates(
        "some example string"
    )
    # TODO: Handle 'response' of type ListCollaborationPrivacyBudgetTemplatesOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCollaborationPrivacyBudgetTemplatesErrorBody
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

**OnSuccess**: <code>[ListCollaborationPrivacyBudgetTemplatesOutput](amazon_clean_rooms/models/list_collaboration_privacy_budget_templates_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[ListCollaborationPrivacyBudgetTemplatesErrorBody](amazon_clean_rooms/errors/list_collaboration_privacy_budget_templates_error.py)&#93;</code>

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
<summary><code>def list_privacy_budget_templates(membership_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListPrivacyBudgetTemplatesOutput</code></summary>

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
try:
    response = client.privacybudgettemplates.list_privacy_budget_templates("some example string")
    # TODO: Handle 'response' of type ListPrivacyBudgetTemplatesOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPrivacyBudgetTemplatesErrorBody
```

**Async**

```python
try:
    response = await async_client.privacybudgettemplates.list_privacy_budget_templates("some example string")
    # TODO: Handle 'response' of type ListPrivacyBudgetTemplatesOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPrivacyBudgetTemplatesErrorBody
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

**OnSuccess**: <code>[ListPrivacyBudgetTemplatesOutput](amazon_clean_rooms/models/list_privacy_budget_templates_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[ListPrivacyBudgetTemplatesErrorBody](amazon_clean_rooms/errors/list_privacy_budget_templates_error.py)&#93;</code>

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
<summary><code>def update_privacy_budget_template(membership_identifier: str, privacy_budget_template_identifier: str, *, body: MembershipsPrivacybudgettemplatesRequestUpdatePrivacyBudgetTemplate | MembershipsPrivacybudgettemplatesRequestUpdatePrivacyBudgetTemplateDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdatePrivacyBudgetTemplateOutput</code></summary>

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
try:
    response = client.privacybudgettemplates.update_privacy_budget_template(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type UpdatePrivacyBudgetTemplateOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePrivacyBudgetTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.privacybudgettemplates.update_privacy_budget_template(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type UpdatePrivacyBudgetTemplateOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePrivacyBudgetTemplateErrorBody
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

**OnSuccess**: <code>[UpdatePrivacyBudgetTemplateOutput](amazon_clean_rooms/models/update_privacy_budget_template_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[UpdatePrivacyBudgetTemplateErrorBody](amazon_clean_rooms/errors/update_privacy_budget_template_error.py)&#93;</code>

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
<summary><code>def get_protected_query(membership_identifier: str, protected_query_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> GetProtectedQueryOutput</code></summary>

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
try:
    response = client.protected_queries.get_protected_query("some example string", "some example string")
    # TODO: Handle 'response' of type GetProtectedQueryOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetProtectedQueryErrorBody
```

**Async**

```python
try:
    response = await async_client.protected_queries.get_protected_query("some example string", "some example string")
    # TODO: Handle 'response' of type GetProtectedQueryOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetProtectedQueryErrorBody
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

**OnSuccess**: <code>[GetProtectedQueryOutput](amazon_clean_rooms/models/get_protected_query_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[GetProtectedQueryErrorBody](amazon_clean_rooms/errors/get_protected_query_error.py)&#93;</code>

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
<summary><code>def list_protected_queries(membership_identifier: str, *, status: str | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListProtectedQueriesOutput</code></summary>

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
try:
    response = client.protected_queries.list_protected_queries("some example string")
    # TODO: Handle 'response' of type ListProtectedQueriesOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListProtectedQueriesErrorBody
```

**Async**

```python
try:
    response = await async_client.protected_queries.list_protected_queries("some example string")
    # TODO: Handle 'response' of type ListProtectedQueriesOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListProtectedQueriesErrorBody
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

**OnSuccess**: <code>[ListProtectedQueriesOutput](amazon_clean_rooms/models/list_protected_queries_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[ListProtectedQueriesErrorBody](amazon_clean_rooms/errors/list_protected_queries_error.py)&#93;</code>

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
<summary><code>def start_protected_query(membership_identifier: str, *, body: MembershipsProtectedQueriesRequestStartProtectedQuery | MembershipsProtectedQueriesRequestStartProtectedQueryDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartProtectedQueryOutput</code></summary>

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
try:
    response = client.protected_queries.start_protected_query("some example string")
    # TODO: Handle 'response' of type StartProtectedQueryOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartProtectedQueryErrorBody
```

**Async**

```python
try:
    response = await async_client.protected_queries.start_protected_query("some example string")
    # TODO: Handle 'response' of type StartProtectedQueryOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartProtectedQueryErrorBody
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

**OnSuccess**: <code>[StartProtectedQueryOutput](amazon_clean_rooms/models/start_protected_query_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[StartProtectedQueryErrorBody](amazon_clean_rooms/errors/start_protected_query_error.py)&#93;</code>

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
<summary><code>def update_protected_query(membership_identifier: str, protected_query_identifier: str, *, body: MembershipsProtectedQueriesRequest | MembershipsProtectedQueriesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateProtectedQueryOutput</code></summary>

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
try:
    response = client.protected_queries.update_protected_query("some example string", "some example string")
    # TODO: Handle 'response' of type UpdateProtectedQueryOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateProtectedQueryErrorBody
```

**Async**

```python
try:
    response = await async_client.protected_queries.update_protected_query("some example string", "some example string")
    # TODO: Handle 'response' of type UpdateProtectedQueryOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateProtectedQueryErrorBody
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

**OnSuccess**: <code>[UpdateProtectedQueryOutput](amazon_clean_rooms/models/update_protected_query_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[UpdateProtectedQueryErrorBody](amazon_clean_rooms/errors/update_protected_query_error.py)&#93;</code>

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
<summary><code>def get_protected_job(membership_identifier: str, protected_job_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> GetProtectedJobOutput</code></summary>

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
try:
    response = client.protectedjobs.get_protected_job("some example string", "some example string")
    # TODO: Handle 'response' of type GetProtectedJobOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetProtectedJobErrorBody
```

**Async**

```python
try:
    response = await async_client.protectedjobs.get_protected_job("some example string", "some example string")
    # TODO: Handle 'response' of type GetProtectedJobOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetProtectedJobErrorBody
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

**OnSuccess**: <code>[GetProtectedJobOutput](amazon_clean_rooms/models/get_protected_job_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[GetProtectedJobErrorBody](amazon_clean_rooms/errors/get_protected_job_error.py)&#93;</code>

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
<summary><code>def list_protected_jobs(membership_identifier: str, *, status: StatusListProtectedJobsOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListProtectedJobsOutput</code></summary>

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
try:
    response = client.protectedjobs.list_protected_jobs("some example string")
    # TODO: Handle 'response' of type ListProtectedJobsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListProtectedJobsErrorBody
```

**Async**

```python
try:
    response = await async_client.protectedjobs.list_protected_jobs("some example string")
    # TODO: Handle 'response' of type ListProtectedJobsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListProtectedJobsErrorBody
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

**OnSuccess**: <code>[ListProtectedJobsOutput](amazon_clean_rooms/models/list_protected_jobs_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[ListProtectedJobsErrorBody](amazon_clean_rooms/errors/list_protected_jobs_error.py)&#93;</code>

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
<summary><code>def start_protected_job(membership_identifier: str, *, body: MembershipsProtectedJobsRequestStartProtectedJob | MembershipsProtectedJobsRequestStartProtectedJobDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartProtectedJobOutput</code></summary>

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
try:
    response = client.protectedjobs.start_protected_job("some example string")
    # TODO: Handle 'response' of type StartProtectedJobOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartProtectedJobErrorBody
```

**Async**

```python
try:
    response = await async_client.protectedjobs.start_protected_job("some example string")
    # TODO: Handle 'response' of type StartProtectedJobOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartProtectedJobErrorBody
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

**OnSuccess**: <code>[StartProtectedJobOutput](amazon_clean_rooms/models/start_protected_job_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[StartProtectedJobErrorBody](amazon_clean_rooms/errors/start_protected_job_error.py)&#93;</code>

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
<summary><code>def update_protected_job(membership_identifier: str, protected_job_identifier: str, *, body: MembershipsProtectedJobsRequest | MembershipsProtectedJobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateProtectedJobOutput</code></summary>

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
try:
    response = client.protectedjobs.update_protected_job("some example string", "some example string")
    # TODO: Handle 'response' of type UpdateProtectedJobOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateProtectedJobErrorBody
```

**Async**

```python
try:
    response = await async_client.protectedjobs.update_protected_job("some example string", "some example string")
    # TODO: Handle 'response' of type UpdateProtectedJobOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateProtectedJobErrorBody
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

**OnSuccess**: <code>[UpdateProtectedJobOutput](amazon_clean_rooms/models/update_protected_job_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[UpdateProtectedJobErrorBody](amazon_clean_rooms/errors/update_protected_job_error.py)&#93;</code>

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
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ListTagsForResourceOutput</code></summary>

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
try:
    response = client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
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

**OnSuccess**: <code>[ListTagsForResourceOutput](amazon_clean_rooms/models/list_tags_for_resource_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[ListTagsForResourceErrorBody](amazon_clean_rooms/errors/list_tags_for_resource_error.py)&#93;</code>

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
<summary><code>def tag_resource(resource_arn: str, *, body: ListTagsForResourceOutput | ListTagsForResourceOutputDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[TagResourceErrorBody](amazon_clean_rooms/errors/tag_resource_error.py)&#93;</code>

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
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_clean_rooms/core/exceptions.py)&#91;[UntagResourceErrorBody](amazon_clean_rooms/errors/untag_resource_error.py)&#93;</code>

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

