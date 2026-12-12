# BulkSellerMediaUpdateItem


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**typology** | **str** |  | [optional] 
**post_offer** | [**UpdateSellerMediaRequestPostOffer**](UpdateSellerMediaRequestPostOffer.md) |  | [optional] 
**link_addition_offer** | [**UpdateSellerMediaRequestLinkAdditionOffer**](UpdateSellerMediaRequestLinkAdditionOffer.md) |  | [optional] 
**extra_services** | [**List[UpdateSellerMediaRequestExtraServicesInner]**](UpdateSellerMediaRequestExtraServicesInner.md) |  | [optional] 
**id** | **UUID** |  | 

## Example

```python
from growwer.models.bulk_seller_media_update_item import BulkSellerMediaUpdateItem

# TODO update the JSON string below
json = "{}"
# create an instance of BulkSellerMediaUpdateItem from a JSON string
bulk_seller_media_update_item_instance = BulkSellerMediaUpdateItem.from_json(json)
# print the JSON string representation of the object
print(BulkSellerMediaUpdateItem.to_json())

# convert the object into a dict
bulk_seller_media_update_item_dict = bulk_seller_media_update_item_instance.to_dict()
# create an instance of BulkSellerMediaUpdateItem from a dict
bulk_seller_media_update_item_from_dict = BulkSellerMediaUpdateItem.from_dict(bulk_seller_media_update_item_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


