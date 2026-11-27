from typing import Literal

DataOrderEventsItemKind = Literal['appointment', 'carrierUpdate', 'note', 'stateChange']

DATA_ORDER_EVENTS_ITEM_KIND_VALUES: set[DataOrderEventsItemKind] = { 'appointment', 'carrierUpdate', 'note', 'stateChange',  }

def check_data_order_events_item_kind(value: str) -> DataOrderEventsItemKind:
    if value in DATA_ORDER_EVENTS_ITEM_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_ORDER_EVENTS_ITEM_KIND_VALUES!r}")
