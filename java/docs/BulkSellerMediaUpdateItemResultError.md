

# BulkSellerMediaUpdateItemResultError

The item error (paths are relative to the item), or null when the item saved.

## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
|**code** | **String** | A stable, machine-readable error code. |  |
|**message** | **String** | A human-readable explanation. It may change. |  |
|**requestId** | **String** | UUID v4 generated per request, or the &#x60;X-Request-Id&#x60; you sent. Quote it when reporting a problem. |  |
|**details** | **Map&lt;String, Object&gt;** | Extra data on some errors, such as the invalid fields of a validation_failed error. |  [optional] |



