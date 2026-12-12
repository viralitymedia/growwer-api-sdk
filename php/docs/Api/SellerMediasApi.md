# Growwer\Api\SellerMediasApi



All URIs are relative to https://tool.growwer.com, except if the operation defines another base path.

| Method | HTTP request | Description |
| ------------- | ------------- | ------------- |
| [**applySellerMediaCompetitiveFees()**](SellerMediasApi.md#applySellerMediaCompetitiveFees) | **POST** /api/v1/seller/medias/{id}/apply-competitive-fees | Lower your fees to the competitive fees Growwer suggests |
| [**bulkCreateSellerMedias()**](SellerMediasApi.md#bulkCreateSellerMedias) | **POST** /api/v1/seller/medias/bulk-create | Register up to 50 medias you sell on |
| [**bulkUpdateSellerMedias()**](SellerMediasApi.md#bulkUpdateSellerMedias) | **POST** /api/v1/seller/medias/bulk-update | Edit up to 50 medias you sell on |
| [**createSellerMedia()**](SellerMediasApi.md#createSellerMedia) | **POST** /api/v1/seller/medias | Register a media you sell on |
| [**deleteSellerMedia()**](SellerMediasApi.md#deleteSellerMedia) | **DELETE** /api/v1/seller/medias/{id} | Delete a media you sell on |
| [**getSellerMedia()**](SellerMediasApi.md#getSellerMedia) | **GET** /api/v1/seller/medias/{id} | Get a media you sell on |
| [**listSellerMedias()**](SellerMediasApi.md#listSellerMedias) | **GET** /api/v1/seller/medias | List the medias you sell on |
| [**updateSellerMedia()**](SellerMediasApi.md#updateSellerMedia) | **PATCH** /api/v1/seller/medias/{id} | Edit the offer of a media you sell on |


## `applySellerMediaCompetitiveFees()`

```php
applySellerMediaCompetitiveFees($id, $idempotency_key): \Growwer\Api\Model\SellerMediaSaved
```

Lower your fees to the competitive fees Growwer suggests

Lowers your post fees for the media to the competitive fees Growwer suggests, per link type: on each link type it lowers the post fee that keeps the media from being competitive, only as far as needed, and keeps the other. That fee, when above the highest whole-euro fee that lists the media at least 1 EUR below its cheapest price on the marketplaces Growwer compares with, is lowered to that fee, and a link type that then still does not list the media at least 1 EUR below that price has that fee lowered by 1 EUR, which does. GET /seller/medias/{id} shows, per side, the highest fee this sets on that side as `competitiveFees`, null for a side it lowers on no link type, and the fees it sets on each link type it lowers as `competitiveFeesByLinkType`. Only fees above their suggestion change: a fee is never raised, a cheaper link type keeps its fee, no link type gains a side it did not offer, and a side without a suggestion keeps your fee.  When there is no suggestion (Growwer sets the media's prices, it has no recent new-post price Growwer compares it with, it already lists below the price Growwer compares it with, or no fee would bring it below), or your fees already are at or below the suggested ones, nothing changes and the answer is 200 with the media as it is.  The fees set are your base fees: a running offer keeps discounting them. As with a fee edit, a change of the price may cancel the managed-service proposals accepted for the media whose price it changes. When the fees set still list the media above the marketplaces that list the same domain cheaper, they are saved, and `warnings` holds a `saved_above_competitors` warning with the competitive fee of each side to lower and how many marketplaces those are. Send no body, or an empty object.

### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure Bearer authorization: apiKey
$config = Growwer\Api\Configuration::getDefaultConfiguration()->setAccessToken('YOUR_ACCESS_TOKEN');


$apiInstance = new Growwer\Api\Api\SellerMediasApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$id = 'id_example'; // string
$idempotency_key = 'idempotency_key_example'; // string | A new key for each write, reused only to retry that same write. 1 to 255 printable ASCII characters without spaces (`!` to `~`); any other value answers 400 `invalid_idempotency_key`.

try {
    $result = $apiInstance->applySellerMediaCompetitiveFees($id, $idempotency_key);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling SellerMediasApi->applySellerMediaCompetitiveFees: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **id** | **string**|  | |
| **idempotency_key** | **string**| A new key for each write, reused only to retry that same write. 1 to 255 printable ASCII characters without spaces (&#x60;!&#x60; to &#x60;~&#x60;); any other value answers 400 &#x60;invalid_idempotency_key&#x60;. | |

### Return type

[**\Growwer\Api\Model\SellerMediaSaved**](../Model/SellerMediaSaved.md)

### Authorization

[apiKey](../../README.md#apiKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `bulkCreateSellerMedias()`

```php
bulkCreateSellerMedias($idempotency_key, $bulk_seller_media_create): \Growwer\Api\Model\BulkSellerMediaCreateResult
```

Register up to 50 medias you sell on

Registers each media as POST /seller/medias would, with its own consents and background review. The response gives the result of each item in request order. Other items can succeed when one is refused. A registered domain answers 409 for that item, naming the media id only when it is yours. Each item costs one rate-limit unit (including the first, covered by the request). A restricted seller receives 409 and a batch that does not fit both rate windows receives 429, without applying any item. Replay the same batch with the same Idempotency-Key after a timeout, including 504. Retry failed items in a new batch with a new key. Only live read-write keys can use this operation.

### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure Bearer authorization: apiKey
$config = Growwer\Api\Configuration::getDefaultConfiguration()->setAccessToken('YOUR_ACCESS_TOKEN');


$apiInstance = new Growwer\Api\Api\SellerMediasApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$idempotency_key = 'idempotency_key_example'; // string | A new key for each write, reused only to retry that same write. 1 to 255 printable ASCII characters without spaces (`!` to `~`); any other value answers 400 `invalid_idempotency_key`.
$bulk_seller_media_create = new \Growwer\Api\Model\BulkSellerMediaCreate(); // \Growwer\Api\Model\BulkSellerMediaCreate

try {
    $result = $apiInstance->bulkCreateSellerMedias($idempotency_key, $bulk_seller_media_create);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling SellerMediasApi->bulkCreateSellerMedias: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **idempotency_key** | **string**| A new key for each write, reused only to retry that same write. 1 to 255 printable ASCII characters without spaces (&#x60;!&#x60; to &#x60;~&#x60;); any other value answers 400 &#x60;invalid_idempotency_key&#x60;. | |
| **bulk_seller_media_create** | [**\Growwer\Api\Model\BulkSellerMediaCreate**](../Model/BulkSellerMediaCreate.md)|  | |

### Return type

[**\Growwer\Api\Model\BulkSellerMediaCreateResult**](../Model/BulkSellerMediaCreateResult.md)

### Authorization

[apiKey](../../README.md#apiKey)

### HTTP request headers

- **Content-Type**: `application/json`
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `bulkUpdateSellerMedias()`

```php
bulkUpdateSellerMedias($idempotency_key, $bulk_seller_media_update): \Growwer\Api\Model\BulkSellerMediaUpdateResult
```

Edit up to 50 medias you sell on

Saves each media as PATCH /seller/medias/{id} would, with the same changed fields and warnings. The response gives the result of each item in request order. Other items can succeed when one is refused. Send each media id once. Each item costs one rate-limit unit (including the first, covered by the request). If the batch cannot fit in both the key and user windows, it answers 429 without applying any item. Replay the same batch with the same Idempotency-Key after a timeout, including 504. Retry failed items in a new batch with a new key. A restricted seller may edit. Only live read-write keys can use this operation.

### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure Bearer authorization: apiKey
$config = Growwer\Api\Configuration::getDefaultConfiguration()->setAccessToken('YOUR_ACCESS_TOKEN');


$apiInstance = new Growwer\Api\Api\SellerMediasApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$idempotency_key = 'idempotency_key_example'; // string | A new key for each write, reused only to retry that same write. 1 to 255 printable ASCII characters without spaces (`!` to `~`); any other value answers 400 `invalid_idempotency_key`.
$bulk_seller_media_update = new \Growwer\Api\Model\BulkSellerMediaUpdate(); // \Growwer\Api\Model\BulkSellerMediaUpdate

try {
    $result = $apiInstance->bulkUpdateSellerMedias($idempotency_key, $bulk_seller_media_update);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling SellerMediasApi->bulkUpdateSellerMedias: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **idempotency_key** | **string**| A new key for each write, reused only to retry that same write. 1 to 255 printable ASCII characters without spaces (&#x60;!&#x60; to &#x60;~&#x60;); any other value answers 400 &#x60;invalid_idempotency_key&#x60;. | |
| **bulk_seller_media_update** | [**\Growwer\Api\Model\BulkSellerMediaUpdate**](../Model/BulkSellerMediaUpdate.md)|  | |

### Return type

[**\Growwer\Api\Model\BulkSellerMediaUpdateResult**](../Model/BulkSellerMediaUpdateResult.md)

### Authorization

[apiKey](../../README.md#apiKey)

### HTTP request headers

- **Content-Type**: `application/json`
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `createSellerMedia()`

```php
createSellerMedia($idempotency_key, $create_seller_media_request): \Growwer\Api\Model\SellerMedia
```

Register a media you sell on

Registers one of your medias, as the media create page does. The media is created with `state: pending_review` and Growwer reviews it in the background, as for a media registered on the web; GET /seller/medias/{id} shows its state.  - `rootUrl` is the media's root URL; `typology` is `blog` or `press`. - `country` and `language` take the codes GET /vocabulary publishes; `topics` and `bannedTopics` take its topic ids, at most 100 each, and no topic may be both; `bannedTopics` left out bans none. - `postOffer.pricingOptions` lists every link type you offer for sponsored posts, at least one. Each option needs at least one fee, and every option must offer the same sides (written by you, written by the buyer or Growwer), as the page requires. Each fee is at least 1 EUR, sent in cents. - `postOffer.maximumLinks` is how many links a sponsored post may hold, 1 to 4; `postOffer.advertisingLabellingPolicy` whether posts are labelled as advertising, `never` when left out; `postOffer.promotedSocialNetworks` the social networks posts are promoted on, none when left out. - `linkAdditionOffer.pricingOptions` lists the link types you offer for adding a link to an existing article; left out, `null` or an empty list offers none. - `extraServices` lists the extra services you offer, none when left out. It is sent at the top level, although GET /seller/medias/{id} reads it inside `postOffer`. - `acceptMediaPublishingTerms` and `declareMediaOwnership` must be `true`: they accept the media publishing terms and declare that you own or manage the media, as the page's checkboxes do, and are recorded as your consents for the media.  A media registered already, by you or by anyone else, is refused with 409 `media_already_registered`. `details.mediaId` names it only when it is yours.  To register up to 50 medias in one request, use POST /seller/medias/bulk-create. Retry a request that got no answer with the same `Idempotency-Key`.

### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure Bearer authorization: apiKey
$config = Growwer\Api\Configuration::getDefaultConfiguration()->setAccessToken('YOUR_ACCESS_TOKEN');


$apiInstance = new Growwer\Api\Api\SellerMediasApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$idempotency_key = 'idempotency_key_example'; // string | A new key for each write, reused only to retry that same write. 1 to 255 printable ASCII characters without spaces (`!` to `~`); any other value answers 400 `invalid_idempotency_key`.
$create_seller_media_request = new \Growwer\Api\Model\CreateSellerMediaRequest(); // \Growwer\Api\Model\CreateSellerMediaRequest

try {
    $result = $apiInstance->createSellerMedia($idempotency_key, $create_seller_media_request);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling SellerMediasApi->createSellerMedia: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **idempotency_key** | **string**| A new key for each write, reused only to retry that same write. 1 to 255 printable ASCII characters without spaces (&#x60;!&#x60; to &#x60;~&#x60;); any other value answers 400 &#x60;invalid_idempotency_key&#x60;. | |
| **create_seller_media_request** | [**\Growwer\Api\Model\CreateSellerMediaRequest**](../Model/CreateSellerMediaRequest.md)|  | |

### Return type

[**\Growwer\Api\Model\SellerMedia**](../Model/SellerMedia.md)

### Authorization

[apiKey](../../README.md#apiKey)

### HTTP request headers

- **Content-Type**: `application/json`
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `deleteSellerMedia()`

```php
deleteSellerMedia($id, $idempotency_key)
```

Delete a media you sell on

Deletes one of your medias, in any state, as the media delete button does. The media must have no order in progress: close or reject its orders first. The API never cancels an order for you, and an order placed while the delete runs is refused, never cancelled.  What goes with the media, as on the web:  - A running offer ends with it, and its managed-service proposals are deleted. - Its finished orders stay, with the media's URL; they read `media.id` null. - Buyers' favourites and discards of the domain stay, as they are kept by domain. - The catalogue search drops the media shortly after the 204, as the search index updates asynchronously.  Repeating the call with the same `Idempotency-Key` answers the same 204 with `Idempotent-Replayed: true`; a new key after the delete answers 404.

### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure Bearer authorization: apiKey
$config = Growwer\Api\Configuration::getDefaultConfiguration()->setAccessToken('YOUR_ACCESS_TOKEN');


$apiInstance = new Growwer\Api\Api\SellerMediasApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$id = 'id_example'; // string
$idempotency_key = 'idempotency_key_example'; // string | A new key for each write, reused only to retry that same write. 1 to 255 printable ASCII characters without spaces (`!` to `~`); any other value answers 400 `invalid_idempotency_key`.

try {
    $apiInstance->deleteSellerMedia($id, $idempotency_key);
} catch (Exception $e) {
    echo 'Exception when calling SellerMediasApi->deleteSellerMedia: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **id** | **string**|  | |
| **idempotency_key** | **string**| A new key for each write, reused only to retry that same write. 1 to 255 printable ASCII characters without spaces (&#x60;!&#x60; to &#x60;~&#x60;); any other value answers 400 &#x60;invalid_idempotency_key&#x60;. | |

### Return type

void (empty response body)

### Authorization

[apiKey](../../README.md#apiKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `getSellerMedia()`

```php
getSellerMedia($id): \Growwer\Api\Model\SellerMedia
```

Get a media you sell on

One of your medias, with your fees, its extras, the competitive fees Growwer suggests and how it performs. Another seller's media is not found.

### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure Bearer authorization: apiKey
$config = Growwer\Api\Configuration::getDefaultConfiguration()->setAccessToken('YOUR_ACCESS_TOKEN');


$apiInstance = new Growwer\Api\Api\SellerMediasApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$id = 'id_example'; // string

try {
    $result = $apiInstance->getSellerMedia($id);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling SellerMediasApi->getSellerMedia: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **id** | **string**|  | |

### Return type

[**\Growwer\Api\Model\SellerMedia**](../Model/SellerMedia.md)

### Authorization

[apiKey](../../README.md#apiKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `listSellerMedias()`

```php
listSellerMedias($state, $sort, $limit, $offset): \Growwer\Api\Model\ListSellerMedias200Response
```

List the medias you sell on

Your medias in every state, with your fees and how they perform, newest first by default.

### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure Bearer authorization: apiKey
$config = Growwer\Api\Configuration::getDefaultConfiguration()->setAccessToken('YOUR_ACCESS_TOKEN');


$apiInstance = new Growwer\Api\Api\SellerMediasApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$state = active,deactivated; // string | Only the medias in one of these states, comma-separated: `analyzing`, `pending_review`, `active`, `deactivated`. An unknown state is refused with 422.
$sort = '-createdAt'; // string | By creation date, number of published orders or publication rate; a leading `-` sorts descending. Medias with no publication rate come first ascending, last descending. Ties come in id order.
$limit = 20; // int | Medias per page, 1 to 100.
$offset = 0; // int | Medias to skip.

try {
    $result = $apiInstance->listSellerMedias($state, $sort, $limit, $offset);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling SellerMediasApi->listSellerMedias: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **state** | **string**| Only the medias in one of these states, comma-separated: &#x60;analyzing&#x60;, &#x60;pending_review&#x60;, &#x60;active&#x60;, &#x60;deactivated&#x60;. An unknown state is refused with 422. | [optional] |
| **sort** | **string**| By creation date, number of published orders or publication rate; a leading &#x60;-&#x60; sorts descending. Medias with no publication rate come first ascending, last descending. Ties come in id order. | [optional] [default to &#39;-createdAt&#39;] |
| **limit** | **int**| Medias per page, 1 to 100. | [optional] [default to 20] |
| **offset** | **int**| Medias to skip. | [optional] [default to 0] |

### Return type

[**\Growwer\Api\Model\ListSellerMedias200Response**](../Model/ListSellerMedias200Response.md)

### Authorization

[apiKey](../../README.md#apiKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `updateSellerMedia()`

```php
updateSellerMedia($id, $idempotency_key, $update_seller_media_request): \Growwer\Api\Model\SellerMediaSaved
```

Edit the offer of a media you sell on

Sets the fees, extra services, typology and post offer characteristics of one of your medias, as the media edit page saves them. Send only the fields you change: a field you send replaces that field wholly, a field you leave out stays as it is, inside `postOffer` too (sending only `postOffer.maximumLinks` keeps your fees).  - `typology` is `blog` or `press`. - `postOffer.pricingOptions` lists every link type you offer for sponsored posts, at least one. A link type you leave out is no longer offered. Each option needs at least one fee, and every option must offer the same sides (written by you, written by the buyer or Growwer), as the page requires. Each fee is at least 1 EUR. - `postOffer.maximumLinks` is how many links a sponsored post may hold, 1 to 4; `postOffer.advertisingLabellingPolicy` whether posts are labelled as advertising (`always` or `never`); `postOffer.promotedSocialNetworks` the full list of social networks posts are promoted on, each once (an empty list for none). - `linkAdditionOffer.pricingOptions` lists the link types you offer for adding a link to an existing article; `null` or an empty list stops offering link additions. - `extraServices` is the full list of extra services you offer; an empty list removes them all. It is sent at the top level, although GET /seller/medias/{id} reads it inside `postOffer`.  The fees are your base fees, the ones GET /seller/medias/{id} returns: while an offer runs, its discount keeps applying on top of them, and `currentCost` shows the result. `currentCost` may be sent back as read and is ignored. Country, language, topics and comments are not edited here.  Adding a post offer pricing option or changing its fees can cancel accepted managed-service proposals on this media whose price rose or whose service is no longer offered. When the save triggers these cancellations, `saved_cancels_accepted_proposals` gives their number in `details.count`, without identifying them. Your fees are always saved, a raise included. When they list the media above the marketplaces that list the same domain cheaper and some fee would list it under them, the 200 carries a `saved_above_competitors` warning in `warnings`, with the competitive fee of each side to lower and how many marketplaces those are. When such a save raises a fee, or adds a side or a link type, the warning is `saved_not_recommended` instead, with the same details: the media is not recommended in buyers' projects while it lists above them, and stays in the catalogue. A restricted seller account may edit its offer.

### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure Bearer authorization: apiKey
$config = Growwer\Api\Configuration::getDefaultConfiguration()->setAccessToken('YOUR_ACCESS_TOKEN');


$apiInstance = new Growwer\Api\Api\SellerMediasApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$id = 'id_example'; // string
$idempotency_key = 'idempotency_key_example'; // string | A new key for each write, reused only to retry that same write. 1 to 255 printable ASCII characters without spaces (`!` to `~`); any other value answers 400 `invalid_idempotency_key`.
$update_seller_media_request = new \Growwer\Api\Model\UpdateSellerMediaRequest(); // \Growwer\Api\Model\UpdateSellerMediaRequest

try {
    $result = $apiInstance->updateSellerMedia($id, $idempotency_key, $update_seller_media_request);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling SellerMediasApi->updateSellerMedia: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **id** | **string**|  | |
| **idempotency_key** | **string**| A new key for each write, reused only to retry that same write. 1 to 255 printable ASCII characters without spaces (&#x60;!&#x60; to &#x60;~&#x60;); any other value answers 400 &#x60;invalid_idempotency_key&#x60;. | |
| **update_seller_media_request** | [**\Growwer\Api\Model\UpdateSellerMediaRequest**](../Model/UpdateSellerMediaRequest.md)|  | |

### Return type

[**\Growwer\Api\Model\SellerMediaSaved**](../Model/SellerMediaSaved.md)

### Authorization

[apiKey](../../README.md#apiKey)

### HTTP request headers

- **Content-Type**: `application/json`
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)
