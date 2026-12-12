# BulkSellerMediaUpdate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[BulkSellerMediaUpdateItem]**](BulkSellerMediaUpdateItem.md) |  | 

## Example

```python
from growwer.models.bulk_seller_media_update import BulkSellerMediaUpdate

# TODO update the JSON string below
json = "{}"
# create an instance of BulkSellerMediaUpdate from a JSON string
bulk_seller_media_update_instance = BulkSellerMediaUpdate.from_json(json)
# print the JSON string representation of the object
print(BulkSellerMediaUpdate.to_json())

# convert the object into a dict
bulk_seller_media_update_dict = bulk_seller_media_update_instance.to_dict()
# create an instance of BulkSellerMediaUpdate from a dict
bulk_seller_media_update_from_dict = BulkSellerMediaUpdate.from_dict(bulk_seller_media_update_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


