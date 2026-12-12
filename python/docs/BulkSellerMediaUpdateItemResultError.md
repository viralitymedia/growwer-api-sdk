# BulkSellerMediaUpdateItemResultError

The item error (paths are relative to the item), or null when the item saved.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**code** | **str** | A stable, machine-readable error code. | 
**message** | **str** | A human-readable explanation. It may change. | 
**request_id** | **str** | UUID v4 generated per request, or the &#x60;X-Request-Id&#x60; you sent. Quote it when reporting a problem. | 
**details** | **Dict[str, object]** | Extra data on some errors, such as the invalid fields of a validation_failed error. | [optional] 

## Example

```python
from growwer.models.bulk_seller_media_update_item_result_error import BulkSellerMediaUpdateItemResultError

# TODO update the JSON string below
json = "{}"
# create an instance of BulkSellerMediaUpdateItemResultError from a JSON string
bulk_seller_media_update_item_result_error_instance = BulkSellerMediaUpdateItemResultError.from_json(json)
# print the JSON string representation of the object
print(BulkSellerMediaUpdateItemResultError.to_json())

# convert the object into a dict
bulk_seller_media_update_item_result_error_dict = bulk_seller_media_update_item_result_error_instance.to_dict()
# create an instance of BulkSellerMediaUpdateItemResultError from a dict
bulk_seller_media_update_item_result_error_from_dict = BulkSellerMediaUpdateItemResultError.from_dict(bulk_seller_media_update_item_result_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


