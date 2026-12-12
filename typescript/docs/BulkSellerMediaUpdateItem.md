
# BulkSellerMediaUpdateItem


## Properties

Name | Type
------------ | -------------
`typology` | string
`postOffer` | [UpdateSellerMediaRequestPostOffer](UpdateSellerMediaRequestPostOffer.md)
`linkAdditionOffer` | [UpdateSellerMediaRequestLinkAdditionOffer](UpdateSellerMediaRequestLinkAdditionOffer.md)
`extraServices` | [Array&lt;UpdateSellerMediaRequestExtraServicesInner&gt;](UpdateSellerMediaRequestExtraServicesInner.md)
`id` | string

## Example

```typescript
import type { BulkSellerMediaUpdateItem } from '@growwer/api'

// TODO: Update the object below with actual values
const example = {
  "typology": null,
  "postOffer": null,
  "linkAdditionOffer": null,
  "extraServices": null,
  "id": null,
} satisfies BulkSellerMediaUpdateItem

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as BulkSellerMediaUpdateItem
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


