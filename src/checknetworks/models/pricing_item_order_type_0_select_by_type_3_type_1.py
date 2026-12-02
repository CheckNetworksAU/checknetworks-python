from typing import Literal

PricingItemOrderType0SelectByType3Type1 = Literal['qualification']

PRICING_ITEM_ORDER_TYPE_0_SELECT_BY_TYPE_3_TYPE_1_VALUES: set[PricingItemOrderType0SelectByType3Type1] = { 'qualification',  }

def check_pricing_item_order_type_0_select_by_type_3_type_1(value: str) -> PricingItemOrderType0SelectByType3Type1:
    if value in PRICING_ITEM_ORDER_TYPE_0_SELECT_BY_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRICING_ITEM_ORDER_TYPE_0_SELECT_BY_TYPE_3_TYPE_1_VALUES!r}")
