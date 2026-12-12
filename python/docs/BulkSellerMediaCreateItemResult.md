# BulkSellerMediaCreateItemResult


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**index** | **int** |  | 
**status** | **int** | HTTP status of the item, such as 201, 409, 422 or 500. | 
**media** | [**BulkSellerMediaUpdateItemResultMedia**](BulkSellerMediaUpdateItemResultMedia.md) |  | 
**warnings** | **List[object]** | Always empty for a create. | 
**error** | [**BulkSellerMediaUpdateItemResultError**](BulkSellerMediaUpdateItemResultError.md) |  | 

## Example

```python
from growwer.models.bulk_seller_media_create_item_result import BulkSellerMediaCreateItemResult

# TODO update the JSON string below
json = "{}"
# create an instance of BulkSellerMediaCreateItemResult from a JSON string
bulk_seller_media_create_item_result_instance = BulkSellerMediaCreateItemResult.from_json(json)
# print the JSON string representation of the object
print(BulkSellerMediaCreateItemResult.to_json())

# convert the object into a dict
bulk_seller_media_create_item_result_dict = bulk_seller_media_create_item_result_instance.to_dict()
# create an instance of BulkSellerMediaCreateItemResult from a dict
bulk_seller_media_create_item_result_from_dict = BulkSellerMediaCreateItemResult.from_dict(bulk_seller_media_create_item_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


