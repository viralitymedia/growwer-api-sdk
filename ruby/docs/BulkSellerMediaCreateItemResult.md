# Growwer::BulkSellerMediaCreateItemResult

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **index** | **Integer** |  |  |
| **status** | **Integer** | HTTP status of the item, such as 201, 409, 422 or 500. |  |
| **media** | [**BulkSellerMediaUpdateItemResultMedia**](BulkSellerMediaUpdateItemResultMedia.md) |  |  |
| **warnings** | **Array&lt;Object&gt;** | Always empty for a create. |  |
| **error** | [**BulkSellerMediaUpdateItemResultError**](BulkSellerMediaUpdateItemResultError.md) |  |  |

## Example

```ruby
require 'growwer'

instance = Growwer::BulkSellerMediaCreateItemResult.new(
  index: null,
  status: null,
  media: null,
  warnings: null,
  error: null
)
```

