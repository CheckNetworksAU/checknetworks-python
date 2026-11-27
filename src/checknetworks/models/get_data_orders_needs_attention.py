from typing import Literal

GetDataOrdersNeedsAttention = Literal['orderAwaitingAction']

GET_DATA_ORDERS_NEEDS_ATTENTION_VALUES: set[GetDataOrdersNeedsAttention] = { 'orderAwaitingAction',  }

def check_get_data_orders_needs_attention(value: str) -> GetDataOrdersNeedsAttention:
    if value in GET_DATA_ORDERS_NEEDS_ATTENTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_DATA_ORDERS_NEEDS_ATTENTION_VALUES!r}")
