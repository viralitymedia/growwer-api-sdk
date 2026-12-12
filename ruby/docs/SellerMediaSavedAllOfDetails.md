# Growwer::SellerMediaSavedAllOfDetails

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **competitive_fees** | [**SellerMediaSavedAllOfDetailsCompetitiveFees**](SellerMediaSavedAllOfDetailsCompetitiveFees.md) |  | [optional] |
| **competitor_count** | **Integer** |  | [optional] |
| **count** | **Integer** | Number of accepted managed-service proposals the save will cancel. Present for saved_cancels_accepted_proposals. | [optional] |

## Example

```ruby
require 'growwer'

instance = Growwer::SellerMediaSavedAllOfDetails.new(
  competitive_fees: null,
  competitor_count: 1,
  count: null
)
```

