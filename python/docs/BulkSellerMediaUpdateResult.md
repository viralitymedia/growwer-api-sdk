# BulkSellerMediaUpdateResult


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[BulkSellerMediaUpdateItemResult]**](BulkSellerMediaUpdateItemResult.md) | Results in request order. Each item reports the status its single-media request would return. | 

## Example

```python
from growwer.models.bulk_seller_media_update_result import BulkSellerMediaUpdateResult

# TODO update the JSON string below
json = "{}"
# create an instance of BulkSellerMediaUpdateResult from a JSON string
bulk_seller_media_update_result_instance = BulkSellerMediaUpdateResult.from_json(json)
# print the JSON string representation of the object
print(BulkSellerMediaUpdateResult.to_json())

# convert the object into a dict
bulk_seller_media_update_result_dict = bulk_seller_media_update_result_instance.to_dict()
# create an instance of BulkSellerMediaUpdateResult from a dict
bulk_seller_media_update_result_from_dict = BulkSellerMediaUpdateResult.from_dict(bulk_seller_media_update_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


