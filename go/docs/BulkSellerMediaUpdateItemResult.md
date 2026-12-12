# BulkSellerMediaUpdateItemResult

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Index** | **int32** |  | 
**Status** | **int32** | HTTP status of the item, such as 200, 404, 422 or 500. | 
**Media** | [**NullableBulkSellerMediaUpdateItemResultMedia**](BulkSellerMediaUpdateItemResultMedia.md) |  | 
**Warnings** | [**[]SellerMediaSavedAllOfWarnings**](SellerMediaSavedAllOfWarnings.md) | Warnings about the save, empty when there are none. &#x60;saved_above_competitors&#x60;: the fees were saved, but the media still lists above the marketplaces that list the same domain cheaper, and some fee would list it under them. &#x60;saved_not_recommended&#x60;: the same, for a save that raised a fee or added a side or link type: the media is not recommended in buyers&#39; projects while it lists above them, and stays in the catalogue. For either competition warning, &#x60;details.competitiveFees&#x60; holds the highest fee of each side that lists it under them (&#x60;feeWhenSellerWritesPost&#x60;, &#x60;feeWhenSellerDoesNotWritePost&#x60;, null when none does, the media does not offer that side, or no fee of that side keeps the media from being competitive, so that none needs lowering) and &#x60;details.competitorCount&#x60; how many marketplaces those are, never which nor their prices. On PATCH and bulk update, &#x60;saved_cancels_accepted_proposals&#x60; may also appear with &#x60;details.count&#x60;, the number of accepted managed-service proposals this save will cancel within a few minutes. | 
**Error** | [**NullableBulkSellerMediaUpdateItemResultError**](BulkSellerMediaUpdateItemResultError.md) |  | 

## Methods

### NewBulkSellerMediaUpdateItemResult

`func NewBulkSellerMediaUpdateItemResult(index int32, status int32, media NullableBulkSellerMediaUpdateItemResultMedia, warnings []SellerMediaSavedAllOfWarnings, error_ NullableBulkSellerMediaUpdateItemResultError, ) *BulkSellerMediaUpdateItemResult`

NewBulkSellerMediaUpdateItemResult instantiates a new BulkSellerMediaUpdateItemResult object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewBulkSellerMediaUpdateItemResultWithDefaults

`func NewBulkSellerMediaUpdateItemResultWithDefaults() *BulkSellerMediaUpdateItemResult`

NewBulkSellerMediaUpdateItemResultWithDefaults instantiates a new BulkSellerMediaUpdateItemResult object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetIndex

`func (o *BulkSellerMediaUpdateItemResult) GetIndex() int32`

GetIndex returns the Index field if non-nil, zero value otherwise.

### GetIndexOk

`func (o *BulkSellerMediaUpdateItemResult) GetIndexOk() (*int32, bool)`

GetIndexOk returns a tuple with the Index field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetIndex

`func (o *BulkSellerMediaUpdateItemResult) SetIndex(v int32)`

SetIndex sets Index field to given value.


### GetStatus

`func (o *BulkSellerMediaUpdateItemResult) GetStatus() int32`

GetStatus returns the Status field if non-nil, zero value otherwise.

### GetStatusOk

`func (o *BulkSellerMediaUpdateItemResult) GetStatusOk() (*int32, bool)`

GetStatusOk returns a tuple with the Status field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetStatus

`func (o *BulkSellerMediaUpdateItemResult) SetStatus(v int32)`

SetStatus sets Status field to given value.


### GetMedia

`func (o *BulkSellerMediaUpdateItemResult) GetMedia() BulkSellerMediaUpdateItemResultMedia`

GetMedia returns the Media field if non-nil, zero value otherwise.

### GetMediaOk

`func (o *BulkSellerMediaUpdateItemResult) GetMediaOk() (*BulkSellerMediaUpdateItemResultMedia, bool)`

GetMediaOk returns a tuple with the Media field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetMedia

`func (o *BulkSellerMediaUpdateItemResult) SetMedia(v BulkSellerMediaUpdateItemResultMedia)`

SetMedia sets Media field to given value.


### SetMediaNil

`func (o *BulkSellerMediaUpdateItemResult) SetMediaNil(b bool)`

 SetMediaNil sets the value for Media to be an explicit nil

### UnsetMedia
`func (o *BulkSellerMediaUpdateItemResult) UnsetMedia()`

UnsetMedia ensures that no value is present for Media, not even an explicit nil
### GetWarnings

`func (o *BulkSellerMediaUpdateItemResult) GetWarnings() []SellerMediaSavedAllOfWarnings`

GetWarnings returns the Warnings field if non-nil, zero value otherwise.

### GetWarningsOk

`func (o *BulkSellerMediaUpdateItemResult) GetWarningsOk() (*[]SellerMediaSavedAllOfWarnings, bool)`

GetWarningsOk returns a tuple with the Warnings field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetWarnings

`func (o *BulkSellerMediaUpdateItemResult) SetWarnings(v []SellerMediaSavedAllOfWarnings)`

SetWarnings sets Warnings field to given value.


### GetError

`func (o *BulkSellerMediaUpdateItemResult) GetError() BulkSellerMediaUpdateItemResultError`

GetError returns the Error field if non-nil, zero value otherwise.

### GetErrorOk

`func (o *BulkSellerMediaUpdateItemResult) GetErrorOk() (*BulkSellerMediaUpdateItemResultError, bool)`

GetErrorOk returns a tuple with the Error field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetError

`func (o *BulkSellerMediaUpdateItemResult) SetError(v BulkSellerMediaUpdateItemResultError)`

SetError sets Error field to given value.


### SetErrorNil

`func (o *BulkSellerMediaUpdateItemResult) SetErrorNil(b bool)`

 SetErrorNil sets the value for Error to be an explicit nil

### UnsetError
`func (o *BulkSellerMediaUpdateItemResult) UnsetError()`

UnsetError ensures that no value is present for Error, not even an explicit nil

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


