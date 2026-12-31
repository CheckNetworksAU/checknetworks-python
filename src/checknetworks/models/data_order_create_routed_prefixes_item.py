from typing import Literal

DataOrderCreateRoutedPrefixesItem = Literal[27, 28, 29, 30, 32]

DATA_ORDER_CREATE_ROUTED_PREFIXES_ITEM_VALUES: set[DataOrderCreateRoutedPrefixesItem] = { 27, 28, 29, 30, 32,  }

def check_data_order_create_routed_prefixes_item(value: int) -> DataOrderCreateRoutedPrefixesItem:
    if value in DATA_ORDER_CREATE_ROUTED_PREFIXES_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_ORDER_CREATE_ROUTED_PREFIXES_ITEM_VALUES!r}")
