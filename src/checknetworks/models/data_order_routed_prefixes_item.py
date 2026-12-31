from typing import Literal

DataOrderRoutedPrefixesItem = Literal[27, 28, 29, 30, 32]

DATA_ORDER_ROUTED_PREFIXES_ITEM_VALUES: set[DataOrderRoutedPrefixesItem] = { 27, 28, 29, 30, 32,  }

def check_data_order_routed_prefixes_item(value: int) -> DataOrderRoutedPrefixesItem:
    if value in DATA_ORDER_ROUTED_PREFIXES_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_ORDER_ROUTED_PREFIXES_ITEM_VALUES!r}")
