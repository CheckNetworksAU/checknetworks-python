from typing import Literal

EndUserSpendTiersReachedItem = Literal[50, 85, 100]

END_USER_SPEND_TIERS_REACHED_ITEM_VALUES: set[EndUserSpendTiersReachedItem] = { 50, 85, 100,  }

def check_end_user_spend_tiers_reached_item(value: int) -> EndUserSpendTiersReachedItem:
    if value in END_USER_SPEND_TIERS_REACHED_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_SPEND_TIERS_REACHED_ITEM_VALUES!r}")
