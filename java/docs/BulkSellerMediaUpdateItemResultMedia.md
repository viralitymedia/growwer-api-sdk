

# BulkSellerMediaUpdateItemResultMedia

The saved media, or null when the item failed.

## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
|**id** | **UUID** |  |  |
|**domain** | **String** |  |  |
|**url** | **String** | The media&#39;s root URL. |  |
|**typology** | [**TypologyEnum**](#TypologyEnum) |  |  |
|**state** | [**StateEnum**](#StateEnum) |  |  |
|**deactivationStrikes** | **Integer** | How many times the media was deactivated for not publishing. |  |
|**country** | **String** | A country code, as in GET /vocabulary, or null for none. |  |
|**language** | **String** | A language code, as in GET /vocabulary. |  |
|**topics** | **List&lt;Integer&gt;** | Topic ids, as in GET /vocabulary. |  |
|**bannedTopics** | **List&lt;Integer&gt;** | The topic ids the media refuses, as in GET /vocabulary. |  |
|**providerComments** | **String** | Your notes for buyers, or null for none. |  |
|**publicationRate** | **Integer** | The share of the media&#39;s orders that were published, in percent, or null without orders. |  |
|**averageDaysToPublication** | **Integer** | The average days from order to publication, or null without published orders. |  |
|**numPublishedOrders** | **Integer** |  |  |
|**onHoliday** | **Boolean** |  |  |
|**flashOffer** | [**SellerMediaFlashOffer**](SellerMediaFlashOffer.md) |  |  |
|**postOffer** | [**BulkSellerMediaUpdateItemResultMediaPostOffer**](BulkSellerMediaUpdateItemResultMediaPostOffer.md) |  |  |
|**linkAdditionOffer** | [**SellerMediaLinkAdditionOffer**](SellerMediaLinkAdditionOffer.md) |  |  |
|**competitiveFees** | [**SellerFeesOrNull**](SellerFeesOrNull.md) | The post fees Growwer suggests to sell more, as the seller media pages do, or null when it suggests none: for each side, the highest fee POST /seller/medias/{id}/apply-competitive-fees would set on that side, else null. The apply lowers, per link type, the post fee that keeps the media from being competitive, only as far as needed, and keeps the other: that fee, when above the highest whole-euro fee that lists the media at least 1 EUR below its cheapest price on the marketplaces Growwer compares with, is lowered to that fee, and lowered by 1 EUR on a link type that then still does not list the media at least 1 EUR below that price. It never raises a fee. Where it lowers several link types, this is the highest per side across them, so a link type&#39;s own new fee can be lower: &#x60;competitiveFeesByLinkType&#x60; gives the fees the apply sets on each link type. |  |
|**competitiveFeesByLinkType** | [**List&lt;SellerMediaCompetitiveFeesByLinkTypeInner&gt;**](SellerMediaCompetitiveFeesByLinkTypeInner.md) | The fees POST /seller/medias/{id}/apply-competitive-fees would set, per link type: one entry per link type it lowers, in the order dofollow, nofollow, citation, or null when it suggests none (exactly when &#x60;competitiveFees&#x60; is null). Per side, the highest of these is &#x60;competitiveFees&#x60;. |  |
|**createdAt** | **OffsetDateTime** |  |  |



## Enum: TypologyEnum

| Name | Value |
|---- | -----|
| BLOG | &quot;blog&quot; |
| PRESS | &quot;press&quot; |



## Enum: StateEnum

| Name | Value |
|---- | -----|
| ANALYZING | &quot;analyzing&quot; |
| PENDING_REVIEW | &quot;pending_review&quot; |
| ACTIVE | &quot;active&quot; |
| DEACTIVATED | &quot;deactivated&quot; |



