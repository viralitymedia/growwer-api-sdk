# BulkSellerMediaCreate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[CreateSellerMediaRequest]**](CreateSellerMediaRequest.md) |  | 

## Example

```python
from growwer.models.bulk_seller_media_create import BulkSellerMediaCreate

# TODO update the JSON string below
json = "{}"
# create an instance of BulkSellerMediaCreate from a JSON string
bulk_seller_media_create_instance = BulkSellerMediaCreate.from_json(json)
# print the JSON string representation of the object
print(BulkSellerMediaCreate.to_json())

# convert the object into a dict
bulk_seller_media_create_dict = bulk_seller_media_create_instance.to_dict()
# create an instance of BulkSellerMediaCreate from a dict
bulk_seller_media_create_from_dict = BulkSellerMediaCreate.from_dict(bulk_seller_media_create_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


