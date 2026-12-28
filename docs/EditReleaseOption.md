
# EditReleaseOption

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**body** | **String** | The new release notes or description |  [optional]
**draft** | **Boolean** | Whether to change the draft status |  [optional]
**makeLatest** | [**MakeLatestEnum**](#MakeLatestEnum) | \&quot;true\&quot; sets the release as the latest, \&quot;false\&quot; keeps the current latest, \&quot;legacy\&quot; returns to the newest stable release by date. If omitted, a newly published release becomes the latest only if it is the newest by date |  [optional]
**name** | **String** | The new display title of the release |  [optional]
**prerelease** | **Boolean** | Whether to change the prerelease status |  [optional]
**tagName** | **String** | The new name of the git tag |  [optional]
**targetCommitish** | **String** | The new target commitish for the release |  [optional]


<a name="MakeLatestEnum"></a>
## Enum: MakeLatestEnum
Name | Value
---- | -----
TRUE | &quot;true&quot;
FALSE | &quot;false&quot;
LEGACY | &quot;legacy&quot;



