# BulkSellerMediaCreateResult

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Items** | [**[]BulkSellerMediaCreateItemResult**](BulkSellerMediaCreateItemResult.md) | Results in request order. Each item reports the status its single-media request would return. | 

## Methods

### NewBulkSellerMediaCreateResult

`func NewBulkSellerMediaCreateResult(items []BulkSellerMediaCreateItemResult, ) *BulkSellerMediaCreateResult`

NewBulkSellerMediaCreateResult instantiates a new BulkSellerMediaCreateResult object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewBulkSellerMediaCreateResultWithDefaults

`func NewBulkSellerMediaCreateResultWithDefaults() *BulkSellerMediaCreateResult`

NewBulkSellerMediaCreateResultWithDefaults instantiates a new BulkSellerMediaCreateResult object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetItems

`func (o *BulkSellerMediaCreateResult) GetItems() []BulkSellerMediaCreateItemResult`

GetItems returns the Items field if non-nil, zero value otherwise.

### GetItemsOk

`func (o *BulkSellerMediaCreateResult) GetItemsOk() (*[]BulkSellerMediaCreateItemResult, bool)`

GetItemsOk returns a tuple with the Items field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetItems

`func (o *BulkSellerMediaCreateResult) SetItems(v []BulkSellerMediaCreateItemResult)`

SetItems sets Items field to given value.



[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


