
# BulkSellerMediaUpdateItemResultError

The item error (paths are relative to the item), or null when the item saved.

## Properties

Name | Type
------------ | -------------
`code` | string
`message` | string
`requestId` | string
`details` | { [key: string]: any; }

## Example

```typescript
import type { BulkSellerMediaUpdateItemResultError } from '@growwer/api'

// TODO: Update the object below with actual values
const example = {
  "code": unauthorized,
  "message": null,
  "requestId": 9b2f6c1e-4d7a-4e3b-8a5f-2c1d0e9f7a64,
  "details": null,
} satisfies BulkSellerMediaUpdateItemResultError

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as BulkSellerMediaUpdateItemResultError
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


