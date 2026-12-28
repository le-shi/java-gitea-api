
# ActionRunnerGroup

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**allowsPublicRepositories** | **Boolean** | Always true, a group can&#39;t exclude public repositories |  [optional]
**_default** | **Boolean** |  |  [optional]
**id** | **Long** |  |  [optional]
**inherited** | **Boolean** | Inherited is true for global groups listed for an organization |  [optional]
**name** | **String** |  |  [optional]
**runnersUrl** | **String** |  |  [optional]
**visibility** | [**VisibilityEnum**](#VisibilityEnum) | Visibility is \&quot;all\&quot; when the group serves all repositories in its scope, \&quot;selected\&quot; otherwise |  [optional]


<a name="VisibilityEnum"></a>
## Enum: VisibilityEnum
Name | Value
---- | -----
ALL | &quot;all&quot;
SELECTED | &quot;selected&quot;



