
# MergeQueueEntry

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**baseBranch** | **String** | Branch the pull request merges into |  [optional]
**enqueuedAt** | [**OffsetDateTime**](OffsetDateTime.md) |  |  [optional]
**enqueuer** | [**User**](User.md) |  |  [optional]
**headSha** | **String** | Head commit of the pull request when it was added |  [optional]
**jump** | **Boolean** | Whether the pull request jumped to the front of the queue |  [optional]
**mergeGroupHeadRef** | **String** | Ref of the queue commit, empty until it is built |  [optional]
**mergeGroupHeadSha** | **String** | Queue commit testing the pull request, empty until it is built |  [optional]
**position** | **Long** | Position in the queue, starting at 1 |  [optional]
**pullRequestIndex** | **Long** | Index of the pull request |  [optional]
**state** | [**StateEnum**](#StateEnum) | queued, awaiting_checks, mergeable or unmergeable |  [optional]


<a name="StateEnum"></a>
## Enum: StateEnum
Name | Value
---- | -----
QUEUED | &quot;queued&quot;
AWAITING_CHECKS | &quot;awaiting_checks&quot;
MERGEABLE | &quot;mergeable&quot;
UNMERGEABLE | &quot;unmergeable&quot;



