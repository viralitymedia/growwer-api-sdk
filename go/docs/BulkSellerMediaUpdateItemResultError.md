# BulkSellerMediaUpdateItemResultError

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Code** | **string** | A stable, machine-readable error code. | 
**Message** | **string** | A human-readable explanation. It may change. | 
**RequestId** | **string** | UUID v4 generated per request, or the &#x60;X-Request-Id&#x60; you sent. Quote it when reporting a problem. | 
**Details** | Pointer to **map[string]interface{}** | Extra data on some errors, such as the invalid fields of a validation_failed error. | [optional] 

## Methods

### NewBulkSellerMediaUpdateItemResultError

`func NewBulkSellerMediaUpdateItemResultError(code string, message string, requestId string, ) *BulkSellerMediaUpdateItemResultError`

NewBulkSellerMediaUpdateItemResultError instantiates a new BulkSellerMediaUpdateItemResultError object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewBulkSellerMediaUpdateItemResultErrorWithDefaults

`func NewBulkSellerMediaUpdateItemResultErrorWithDefaults() *BulkSellerMediaUpdateItemResultError`

NewBulkSellerMediaUpdateItemResultErrorWithDefaults instantiates a new BulkSellerMediaUpdateItemResultError object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetCode

`func (o *BulkSellerMediaUpdateItemResultError) GetCode() string`

GetCode returns the Code field if non-nil, zero value otherwise.

### GetCodeOk

`func (o *BulkSellerMediaUpdateItemResultError) GetCodeOk() (*string, bool)`

GetCodeOk returns a tuple with the Code field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetCode

`func (o *BulkSellerMediaUpdateItemResultError) SetCode(v string)`

SetCode sets Code field to given value.


### GetMessage

`func (o *BulkSellerMediaUpdateItemResultError) GetMessage() string`

GetMessage returns the Message field if non-nil, zero value otherwise.

### GetMessageOk

`func (o *BulkSellerMediaUpdateItemResultError) GetMessageOk() (*string, bool)`

GetMessageOk returns a tuple with the Message field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetMessage

`func (o *BulkSellerMediaUpdateItemResultError) SetMessage(v string)`

SetMessage sets Message field to given value.


### GetRequestId

`func (o *BulkSellerMediaUpdateItemResultError) GetRequestId() string`

GetRequestId returns the RequestId field if non-nil, zero value otherwise.

### GetRequestIdOk

`func (o *BulkSellerMediaUpdateItemResultError) GetRequestIdOk() (*string, bool)`

GetRequestIdOk returns a tuple with the RequestId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetRequestId

`func (o *BulkSellerMediaUpdateItemResultError) SetRequestId(v string)`

SetRequestId sets RequestId field to given value.


### GetDetails

`func (o *BulkSellerMediaUpdateItemResultError) GetDetails() map[string]interface{}`

GetDetails returns the Details field if non-nil, zero value otherwise.

### GetDetailsOk

`func (o *BulkSellerMediaUpdateItemResultError) GetDetailsOk() (*map[string]interface{}, bool)`

GetDetailsOk returns a tuple with the Details field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetDetails

`func (o *BulkSellerMediaUpdateItemResultError) SetDetails(v map[string]interface{})`

SetDetails sets Details field to given value.

### HasDetails

`func (o *BulkSellerMediaUpdateItemResultError) HasDetails() bool`

HasDetails returns a boolean if a field has been set.


[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


