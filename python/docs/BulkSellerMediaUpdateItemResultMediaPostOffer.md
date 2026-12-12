# BulkSellerMediaUpdateItemResultMediaPostOffer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**pricing_options** | [**List[SellerMediaPostOfferPricingOptionsInner]**](SellerMediaPostOfferPricingOptionsInner.md) | One entry per link type you offer. | 
**maximum_links** | **int** | How many links a sponsored post may hold, 1 to 4. | 
**advertising_labelling_policy** | **str** | Whether sponsored posts are labelled as advertising. | 
**promoted_social_networks** | **List[str]** | The social networks sponsored posts are promoted on. | 
**extra_services** | [**List[BulkSellerMediaUpdateItemResultMediaPostOfferExtraServicesInner]**](BulkSellerMediaUpdateItemResultMediaPostOfferExtraServicesInner.md) | Read here, but PATCH /seller/medias/{id} and POST /seller/medias take it at the top level of the body. | 

## Example

```python
from growwer.models.bulk_seller_media_update_item_result_media_post_offer import BulkSellerMediaUpdateItemResultMediaPostOffer

# TODO update the JSON string below
json = "{}"
# create an instance of BulkSellerMediaUpdateItemResultMediaPostOffer from a JSON string
bulk_seller_media_update_item_result_media_post_offer_instance = BulkSellerMediaUpdateItemResultMediaPostOffer.from_json(json)
# print the JSON string representation of the object
print(BulkSellerMediaUpdateItemResultMediaPostOffer.to_json())

# convert the object into a dict
bulk_seller_media_update_item_result_media_post_offer_dict = bulk_seller_media_update_item_result_media_post_offer_instance.to_dict()
# create an instance of BulkSellerMediaUpdateItemResultMediaPostOffer from a dict
bulk_seller_media_update_item_result_media_post_offer_from_dict = BulkSellerMediaUpdateItemResultMediaPostOffer.from_dict(bulk_seller_media_update_item_result_media_post_offer_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


