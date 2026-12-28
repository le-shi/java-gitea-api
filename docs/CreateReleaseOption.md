
# CreateReleaseOption

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**body** | **String** | The release notes or description |  [optional]
**draft** | **Boolean** | Whether to create the release as a draft |  [optional]
**makeLatest** | [**MakeLatestEnum**](#MakeLatestEnum) | \&quot;true\&quot; sets the release as the latest, \&quot;false\&quot; keeps the current latest, \&quot;legacy\&quot; returns to the newest stable release by date. If omitted, a newly published release becomes the latest only if it is the newest by date |  [optional]
**name** | **String** | The display title of the release |  [optional]
**prerelease** | **Boolean** | Whether to mark the release as a prerelease |  [optional]
**tagMessage** | **String** | The message for the git tag |  [optional]
**tagName** | **String** |  | 
**targetCommitish** | **String** | The target commitish for the release |  [optional]


<a name="MakeLatestEnum"></a>
## Enum: MakeLatestEnum
Name | Value
---- | -----
TRUE | &quot;true&quot;
FALSE | &quot;false&quot;
LEGACY | &quot;legacy&quot;



