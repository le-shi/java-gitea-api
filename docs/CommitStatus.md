
# CommitStatus

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**context** | **String** | Context is the unique context identifier for the status |  [optional]
**createdAt** | [**OffsetDateTime**](OffsetDateTime.md) |  |  [optional]
**creator** | [**User**](User.md) |  |  [optional]
**description** | **String** | Description provides a brief description of the status |  [optional]
**id** | **Long** | ID is the unique identifier for the commit status |  [optional]
**status** | [**StatusEnum**](#StatusEnum) | State represents the status state (pending, running, success, error, failure, warning, skipped) |  [optional]
**targetUrl** | **String** | TargetURL is the URL to link to for more details |  [optional]
**updatedAt** | [**OffsetDateTime**](OffsetDateTime.md) |  |  [optional]
**url** | **String** | URL is the API URL for this status |  [optional]


<a name="StatusEnum"></a>
## Enum: StatusEnum
Name | Value
---- | -----
PENDING | &quot;pending&quot;
RUNNING | &quot;running&quot;
SUCCESS | &quot;success&quot;
ERROR | &quot;error&quot;
FAILURE | &quot;failure&quot;
WARNING | &quot;warning&quot;
SKIPPED | &quot;skipped&quot;



