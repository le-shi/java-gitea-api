
# AccessToken

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**createdAt** | [**OffsetDateTime**](OffsetDateTime.md) | The timestamp when the token was created |  [optional]
**expiresAt** | [**OffsetDateTime**](OffsetDateTime.md) | The timestamp when the token expires, null if it never expires |  [optional]
**id** | **Long** | The unique identifier of the access token |  [optional]
**lastUsedAt** | [**OffsetDateTime**](OffsetDateTime.md) | The timestamp when the token was last used |  [optional]
**name** | **String** | The name of the access token |  [optional]
**scopes** | **List&lt;String&gt;** | The scopes granted to this access token |  [optional]
**sha1** | **String** | The SHA1 hash of the access token |  [optional]
**tokenLastEight** | **String** | The last eight characters of the token |  [optional]



