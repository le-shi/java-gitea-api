
# CreateStatusOption

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**context** | **String** | Context is the unique context identifier for the status |  [optional]
**description** | **String** | Description provides a brief description of the status |  [optional]
**state** | [**StateEnum**](#StateEnum) | State represents the status state to set (pending, running, success, error, failure, warning, skipped) |  [optional]
**targetUrl** | **String** | TargetURL is the http(s) or relative URL to link to for more details |  [optional]


<a name="StateEnum"></a>
## Enum: StateEnum
Name | Value
---- | -----
PENDING | &quot;pending&quot;
RUNNING | &quot;running&quot;
SUCCESS | &quot;success&quot;
ERROR | &quot;error&quot;
FAILURE | &quot;failure&quot;
WARNING | &quot;warning&quot;
SKIPPED | &quot;skipped&quot;



