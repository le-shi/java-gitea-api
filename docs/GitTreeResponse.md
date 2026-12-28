
# GitTreeResponse

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**page** | **Long** | Page is the current page number for pagination |  [optional]
**sha** | **String** | SHA is the tree object SHA |  [optional]
**totalCount** | **Long** | TotalCount is the number of entries available across all pages |  [optional]
**tree** | [**List&lt;GitEntry&gt;**](GitEntry.md) | Entries contains the tree entries (files and directories) |  [optional]
**truncated** | **Boolean** | Truncated is true if more entries follow this page or a limit cut the recursive listing short |  [optional]
**url** | **String** | URL is the API URL for this tree |  [optional]



