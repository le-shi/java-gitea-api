
# MergePullRequestOption

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**deleteBranchAfterMerge** | **Boolean** |  |  [optional]
**_do** | [**DoEnum**](#DoEnum) | The merge style, defaults to the default merge style of the repository |  [optional]
**forceMerge** | **Boolean** |  |  [optional]
**headCommitId** | **String** |  |  [optional]
**mergeCommitId** | **String** |  |  [optional]
**mergeMessageField** | **String** |  |  [optional]
**mergeTitleField** | **String** |  |  [optional]
**mergeWhenChecksSucceed** | **Boolean** | Merge once branch protection requirements like required status checks and approvals are met. Other checks are not awaited. |  [optional]


<a name="DoEnum"></a>
## Enum: DoEnum
Name | Value
---- | -----
MERGE | &quot;merge&quot;
REBASE | &quot;rebase&quot;
REBASE_MERGE | &quot;rebase-merge&quot;
SQUASH | &quot;squash&quot;
FAST_FORWARD_ONLY | &quot;fast-forward-only&quot;
MANUALLY_MERGED | &quot;manually-merged&quot;



