# SellerMediaSavedAllOfDetails


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**competitive_fees** | [**SellerMediaSavedAllOfDetailsCompetitiveFees**](SellerMediaSavedAllOfDetailsCompetitiveFees.md) |  | [optional] 
**competitor_count** | **int** |  | [optional] 
**count** | **int** | Number of accepted managed-service proposals the save will cancel. Present for saved_cancels_accepted_proposals. | [optional] 

## Example

```python
from growwer.models.seller_media_saved_all_of_details import SellerMediaSavedAllOfDetails

# TODO update the JSON string below
json = "{}"
# create an instance of SellerMediaSavedAllOfDetails from a JSON string
seller_media_saved_all_of_details_instance = SellerMediaSavedAllOfDetails.from_json(json)
# print the JSON string representation of the object
print(SellerMediaSavedAllOfDetails.to_json())

# convert the object into a dict
seller_media_saved_all_of_details_dict = seller_media_saved_all_of_details_instance.to_dict()
# create an instance of SellerMediaSavedAllOfDetails from a dict
seller_media_saved_all_of_details_from_dict = SellerMediaSavedAllOfDetails.from_dict(seller_media_saved_all_of_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


