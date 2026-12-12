
# BulkSellerMediaUpdateItemResult


## Properties

Name | Type
------------ | -------------
`index` | number
`status` | number
`media` | [BulkSellerMediaUpdateItemResultMedia](BulkSellerMediaUpdateItemResultMedia.md)
`warnings` | [Array&lt;SellerMediaSavedAllOfWarnings&gt;](SellerMediaSavedAllOfWarnings.md)
`error` | [BulkSellerMediaUpdateItemResultError](BulkSellerMediaUpdateItemResultError.md)

## Example

```typescript
import type { BulkSellerMediaUpdateItemResult } from '@growwer/api'

// TODO: Update the object below with actual values
const example = {
  "index": null,
  "status": null,
  "media": null,
  "warnings": null,
  "error": null,
} satisfies BulkSellerMediaUpdateItemResult

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as BulkSellerMediaUpdateItemResult
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


