# BulkSellerMediaCreateItemResult

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Index** | **int32** |  | 
**Status** | **int32** | HTTP status of the item, such as 201, 409, 422 or 500. | 
**Media** | [**NullableBulkSellerMediaUpdateItemResultMedia**](BulkSellerMediaUpdateItemResultMedia.md) |  | 
**Warnings** | **[]map[string]interface{}** | Always empty for a create. | 
**Error** | [**NullableBulkSellerMediaUpdateItemResultError**](BulkSellerMediaUpdateItemResultError.md) |  | 

## Methods

### NewBulkSellerMediaCreateItemResult

`func NewBulkSellerMediaCreateItemResult(index int32, status int32, media NullableBulkSellerMediaUpdateItemResultMedia, warnings []map[string]interface{}, error_ NullableBulkSellerMediaUpdateItemResultError, ) *BulkSellerMediaCreateItemResult`

NewBulkSellerMediaCreateItemResult instantiates a new BulkSellerMediaCreateItemResult object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewBulkSellerMediaCreateItemResultWithDefaults

`func NewBulkSellerMediaCreateItemResultWithDefaults() *BulkSellerMediaCreateItemResult`

NewBulkSellerMediaCreateItemResultWithDefaults instantiates a new BulkSellerMediaCreateItemResult object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetIndex

`func (o *BulkSellerMediaCreateItemResult) GetIndex() int32`

GetIndex returns the Index field if non-nil, zero value otherwise.

### GetIndexOk

`func (o *BulkSellerMediaCreateItemResult) GetIndexOk() (*int32, bool)`

GetIndexOk returns a tuple with the Index field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetIndex

`func (o *BulkSellerMediaCreateItemResult) SetIndex(v int32)`

SetIndex sets Index field to given value.


### GetStatus

`func (o *BulkSellerMediaCreateItemResult) GetStatus() int32`

GetStatus returns the Status field if non-nil, zero value otherwise.

### GetStatusOk

`func (o *BulkSellerMediaCreateItemResult) GetStatusOk() (*int32, bool)`

GetStatusOk returns a tuple with the Status field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetStatus

`func (o *BulkSellerMediaCreateItemResult) SetStatus(v int32)`

SetStatus sets Status field to given value.


### GetMedia

`func (o *BulkSellerMediaCreateItemResult) GetMedia() BulkSellerMediaUpdateItemResultMedia`

GetMedia returns the Media field if non-nil, zero value otherwise.

### GetMediaOk

`func (o *BulkSellerMediaCreateItemResult) GetMediaOk() (*BulkSellerMediaUpdateItemResultMedia, bool)`

GetMediaOk returns a tuple with the Media field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetMedia

`func (o *BulkSellerMediaCreateItemResult) SetMedia(v BulkSellerMediaUpdateItemResultMedia)`

SetMedia sets Media field to given value.


### SetMediaNil

`func (o *BulkSellerMediaCreateItemResult) SetMediaNil(b bool)`

 SetMediaNil sets the value for Media to be an explicit nil

### UnsetMedia
`func (o *BulkSellerMediaCreateItemResult) UnsetMedia()`

UnsetMedia ensures that no value is present for Media, not even an explicit nil
### GetWarnings

`func (o *BulkSellerMediaCreateItemResult) GetWarnings() []map[string]interface{}`

GetWarnings returns the Warnings field if non-nil, zero value otherwise.

### GetWarningsOk

`func (o *BulkSellerMediaCreateItemResult) GetWarningsOk() (*[]map[string]interface{}, bool)`

GetWarningsOk returns a tuple with the Warnings field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetWarnings

`func (o *BulkSellerMediaCreateItemResult) SetWarnings(v []map[string]interface{})`

SetWarnings sets Warnings field to given value.


### GetError

`func (o *BulkSellerMediaCreateItemResult) GetError() BulkSellerMediaUpdateItemResultError`

GetError returns the Error field if non-nil, zero value otherwise.

### GetErrorOk

`func (o *BulkSellerMediaCreateItemResult) GetErrorOk() (*BulkSellerMediaUpdateItemResultError, bool)`

GetErrorOk returns a tuple with the Error field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetError

`func (o *BulkSellerMediaCreateItemResult) SetError(v BulkSellerMediaUpdateItemResultError)`

SetError sets Error field to given value.


### SetErrorNil

`func (o *BulkSellerMediaCreateItemResult) SetErrorNil(b bool)`

 SetErrorNil sets the value for Error to be an explicit nil

### UnsetError
`func (o *BulkSellerMediaCreateItemResult) UnsetError()`

UnsetError ensures that no value is present for Error, not even an explicit nil

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


