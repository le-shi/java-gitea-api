
# PullReviewComment

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**body** | **String** |  |  [optional]
**commitId** | **String** |  |  [optional]
**createdAt** | [**OffsetDateTime**](OffsetDateTime.md) |  |  [optional]
**diffHunk** | **String** |  |  [optional]
**htmlUrl** | **String** |  |  [optional]
**id** | **Long** |  |  [optional]
**inReplyToId** | **Long** | the comment that started the conversation, only set on replies |  [optional]
**line** | **Integer** | the last commented line in the current diff, null if the comment is outdated |  [optional]
**originalCommitId** | **String** | the pull request head the comment was written on |  [optional]
**originalLine** | **Integer** | the last line the comment was written on |  [optional]
**originalPosition** | **Integer** | the line if it is on the left side, otherwise 0 |  [optional]
**originalStartLine** | **Integer** | the first line a multi-line comment was written on, null for a single line |  [optional]
**path** | **String** |  |  [optional]
**position** | **Integer** | the line if it is on the right side, otherwise 0 |  [optional]
**pullRequestReviewId** | **Long** |  |  [optional]
**pullRequestUrl** | **String** |  |  [optional]
**resolver** | [**User**](User.md) |  |  [optional]
**side** | [**SideEnum**](#SideEnum) |  |  [optional]
**startLine** | **Integer** | the first line of a multi-line comment, null for a single line or if the comment is outdated |  [optional]
**startSide** | [**StartSideEnum**](#StartSideEnum) | null for a single line |  [optional]
**updatedAt** | [**OffsetDateTime**](OffsetDateTime.md) |  |  [optional]
**user** | [**User**](User.md) |  |  [optional]


<a name="SideEnum"></a>
## Enum: SideEnum
Name | Value
---- | -----
LEFT | &quot;LEFT&quot;
RIGHT | &quot;RIGHT&quot;


<a name="StartSideEnum"></a>
## Enum: StartSideEnum
Name | Value
---- | -----
LEFT | &quot;LEFT&quot;
RIGHT | &quot;RIGHT&quot;



