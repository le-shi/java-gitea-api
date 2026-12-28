
# CreateActionRunnerGroupOption

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **String** |  | 
**runners** | **List&lt;Long&gt;** | IDs of the runners to move into the group |  [optional]
**selectedRepositoryIds** | **List&lt;Long&gt;** | IDs of the repositories that can use the group, ignored unless visibility is \&quot;selected\&quot; |  [optional]
**visibility** | [**VisibilityEnum**](#VisibilityEnum) | Which repositories in the group&#39;s scope can use the group, \&quot;selected\&quot; if omitted |  [optional]


<a name="VisibilityEnum"></a>
## Enum: VisibilityEnum
Name | Value
---- | -----
ALL | &quot;all&quot;
SELECTED | &quot;selected&quot;



