# BulkSellerMediaUpdateItem

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Typology** | Pointer to **string** |  | [optional] 
**PostOffer** | Pointer to [**UpdateSellerMediaRequestPostOffer**](UpdateSellerMediaRequestPostOffer.md) |  | [optional] 
**LinkAdditionOffer** | Pointer to [**NullableUpdateSellerMediaRequestLinkAdditionOffer**](UpdateSellerMediaRequestLinkAdditionOffer.md) |  | [optional] 
**ExtraServices** | Pointer to [**[]UpdateSellerMediaRequestExtraServicesInner**](UpdateSellerMediaRequestExtraServicesInner.md) |  | [optional] 
**Id** | **string** |  | 

## Methods

### NewBulkSellerMediaUpdateItem

`func NewBulkSellerMediaUpdateItem(id string, ) *BulkSellerMediaUpdateItem`

NewBulkSellerMediaUpdateItem instantiates a new BulkSellerMediaUpdateItem object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewBulkSellerMediaUpdateItemWithDefaults

`func NewBulkSellerMediaUpdateItemWithDefaults() *BulkSellerMediaUpdateItem`

NewBulkSellerMediaUpdateItemWithDefaults instantiates a new BulkSellerMediaUpdateItem object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetTypology

`func (o *BulkSellerMediaUpdateItem) GetTypology() string`

GetTypology returns the Typology field if non-nil, zero value otherwise.

### GetTypologyOk

`func (o *BulkSellerMediaUpdateItem) GetTypologyOk() (*string, bool)`

GetTypologyOk returns a tuple with the Typology field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetTypology

`func (o *BulkSellerMediaUpdateItem) SetTypology(v string)`

SetTypology sets Typology field to given value.

### HasTypology

`func (o *BulkSellerMediaUpdateItem) HasTypology() bool`

HasTypology returns a boolean if a field has been set.

### GetPostOffer

`func (o *BulkSellerMediaUpdateItem) GetPostOffer() UpdateSellerMediaRequestPostOffer`

GetPostOffer returns the PostOffer field if non-nil, zero value otherwise.

### GetPostOfferOk

`func (o *BulkSellerMediaUpdateItem) GetPostOfferOk() (*UpdateSellerMediaRequestPostOffer, bool)`

GetPostOfferOk returns a tuple with the PostOffer field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPostOffer

`func (o *BulkSellerMediaUpdateItem) SetPostOffer(v UpdateSellerMediaRequestPostOffer)`

SetPostOffer sets PostOffer field to given value.

### HasPostOffer

`func (o *BulkSellerMediaUpdateItem) HasPostOffer() bool`

HasPostOffer returns a boolean if a field has been set.

### GetLinkAdditionOffer

`func (o *BulkSellerMediaUpdateItem) GetLinkAdditionOffer() UpdateSellerMediaRequestLinkAdditionOffer`

GetLinkAdditionOffer returns the LinkAdditionOffer field if non-nil, zero value otherwise.

### GetLinkAdditionOfferOk

`func (o *BulkSellerMediaUpdateItem) GetLinkAdditionOfferOk() (*UpdateSellerMediaRequestLinkAdditionOffer, bool)`

GetLinkAdditionOfferOk returns a tuple with the LinkAdditionOffer field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetLinkAdditionOffer

`func (o *BulkSellerMediaUpdateItem) SetLinkAdditionOffer(v UpdateSellerMediaRequestLinkAdditionOffer)`

SetLinkAdditionOffer sets LinkAdditionOffer field to given value.

### HasLinkAdditionOffer

`func (o *BulkSellerMediaUpdateItem) HasLinkAdditionOffer() bool`

HasLinkAdditionOffer returns a boolean if a field has been set.

### SetLinkAdditionOfferNil

`func (o *BulkSellerMediaUpdateItem) SetLinkAdditionOfferNil(b bool)`

 SetLinkAdditionOfferNil sets the value for LinkAdditionOffer to be an explicit nil

### UnsetLinkAdditionOffer
`func (o *BulkSellerMediaUpdateItem) UnsetLinkAdditionOffer()`

UnsetLinkAdditionOffer ensures that no value is present for LinkAdditionOffer, not even an explicit nil
### GetExtraServices

`func (o *BulkSellerMediaUpdateItem) GetExtraServices() []UpdateSellerMediaRequestExtraServicesInner`

GetExtraServices returns the ExtraServices field if non-nil, zero value otherwise.

### GetExtraServicesOk

`func (o *BulkSellerMediaUpdateItem) GetExtraServicesOk() (*[]UpdateSellerMediaRequestExtraServicesInner, bool)`

GetExtraServicesOk returns a tuple with the ExtraServices field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetExtraServices

`func (o *BulkSellerMediaUpdateItem) SetExtraServices(v []UpdateSellerMediaRequestExtraServicesInner)`

SetExtraServices sets ExtraServices field to given value.

### HasExtraServices

`func (o *BulkSellerMediaUpdateItem) HasExtraServices() bool`

HasExtraServices returns a boolean if a field has been set.

### GetId

`func (o *BulkSellerMediaUpdateItem) GetId() string`

GetId returns the Id field if non-nil, zero value otherwise.

### GetIdOk

`func (o *BulkSellerMediaUpdateItem) GetIdOk() (*string, bool)`

GetIdOk returns a tuple with the Id field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetId

`func (o *BulkSellerMediaUpdateItem) SetId(v string)`

SetId sets Id field to given value.



[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


