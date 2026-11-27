from typing import Literal

EventTypeItemReferenceTypeType2Type1 = Literal['appointment', 'order', 'outage', 'service']

EVENT_TYPE_ITEM_REFERENCE_TYPE_TYPE_2_TYPE_1_VALUES: set[EventTypeItemReferenceTypeType2Type1] = { 'appointment', 'order', 'outage', 'service',  }

def check_event_type_item_reference_type_type_2_type_1(value: str) -> EventTypeItemReferenceTypeType2Type1:
    if value in EVENT_TYPE_ITEM_REFERENCE_TYPE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {EVENT_TYPE_ITEM_REFERENCE_TYPE_TYPE_2_TYPE_1_VALUES!r}")
