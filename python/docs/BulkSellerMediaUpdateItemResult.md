# BulkSellerMediaUpdateItemResult


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**index** | **int** |  | 
**status** | **int** | HTTP status of the item, such as 200, 404, 422 or 500. | 
**media** | [**BulkSellerMediaUpdateItemResultMedia**](BulkSellerMediaUpdateItemResultMedia.md) |  | 
**warnings** | [**List[SellerMediaSavedAllOfWarnings]**](SellerMediaSavedAllOfWarnings.md) | Warnings about the save, empty when there are none. &#x60;saved_above_competitors&#x60;: the fees were saved, but the media still lists above the marketplaces that list the same domain cheaper, and some fee would list it under them. &#x60;saved_not_recommended&#x60;: the same, for a save that raised a fee or added a side or link type: the media is not recommended in buyers&#39; projects while it lists above them, and stays in the catalogue. For either competition warning, &#x60;details.competitiveFees&#x60; holds the highest fee of each side that lists it under them (&#x60;feeWhenSellerWritesPost&#x60;, &#x60;feeWhenSellerDoesNotWritePost&#x60;, null when none does, the media does not offer that side, or no fee of that side keeps the media from being competitive, so that none needs lowering) and &#x60;details.competitorCount&#x60; how many marketplaces those are, never which nor their prices. On PATCH and bulk update, &#x60;saved_cancels_accepted_proposals&#x60; may also appear with &#x60;details.count&#x60;, the number of accepted managed-service proposals this save will cancel within a few minutes. | 
**error** | [**BulkSellerMediaUpdateItemResultError**](BulkSellerMediaUpdateItemResultError.md) |  | 

## Example

```python
from growwer.models.bulk_seller_media_update_item_result import BulkSellerMediaUpdateItemResult

# TODO update the JSON string below
json = "{}"
# create an instance of BulkSellerMediaUpdateItemResult from a JSON string
bulk_seller_media_update_item_result_instance = BulkSellerMediaUpdateItemResult.from_json(json)
# print the JSON string representation of the object
print(BulkSellerMediaUpdateItemResult.to_json())

# convert the object into a dict
bulk_seller_media_update_item_result_dict = bulk_seller_media_update_item_result_instance.to_dict()
# create an instance of BulkSellerMediaUpdateItemResult from a dict
bulk_seller_media_update_item_result_from_dict = BulkSellerMediaUpdateItemResult.from_dict(bulk_seller_media_update_item_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


