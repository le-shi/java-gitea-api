
# BranchProtectionMergeQueueOption

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**checkResponseTimeoutMinutes** | **Long** | Minutes after which required checks that did not report count as failed |  [optional]
**groupingStrategy** | [**GroupingStrategyEnum**](#GroupingStrategyEnum) | ALLGREEN requires every entry to pass, HEADGREEN only the last entry of a group |  [optional]
**maxEntriesToBuild** | **Long** | Maximum number of queue entries built and tested at the same time, 0 pauses new builds |  [optional]
**maxEntriesToMerge** | **Long** | Maximum number of pull requests merged together |  [optional]
**mergeMethod** | [**MergeMethodEnum**](#MergeMethodEnum) | merge, rebase, rebase-merge or squash |  [optional]
**minEntriesToMerge** | **Long** | Minimum number of pull requests merged together |  [optional]
**minEntriesToMergeWaitMinutes** | **Long** | Minutes to wait for the minimum group size before merging anyway |  [optional]


<a name="GroupingStrategyEnum"></a>
## Enum: GroupingStrategyEnum
Name | Value
---- | -----
ALLGREEN | &quot;ALLGREEN&quot;
HEADGREEN | &quot;HEADGREEN&quot;


<a name="MergeMethodEnum"></a>
## Enum: MergeMethodEnum
Name | Value
---- | -----
MERGE | &quot;merge&quot;
REBASE | &quot;rebase&quot;
REBASE_MERGE | &quot;rebase-merge&quot;
SQUASH | &quot;squash&quot;



