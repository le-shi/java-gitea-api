
# CreatePullReviewComment

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**body** | **String** |  |  [optional]
**line** | **Integer** | the line to comment on, or the last one of a multi-line comment |  [optional]
**newPosition** | **Long** | alternative to line on the right side |  [optional]
**oldPosition** | **Long** | alternative to line on the left side |  [optional]
**path** | **String** | the tree path | 
**side** | [**SideEnum**](#SideEnum) | defaults to RIGHT |  [optional]
**startLine** | **Integer** | the first line of a multi-line comment |  [optional]
**startSide** | [**StartSideEnum**](#StartSideEnum) | defaults to side |  [optional]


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



