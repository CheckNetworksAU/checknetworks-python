from typing import Literal

TransitChangeQuoteChangesItemField = Literal['burstLimitMbps', 'burstPolicy', 'commitMbps']

TRANSIT_CHANGE_QUOTE_CHANGES_ITEM_FIELD_VALUES: set[TransitChangeQuoteChangesItemField] = { 'burstLimitMbps', 'burstPolicy', 'commitMbps',  }

def check_transit_change_quote_changes_item_field(value: str) -> TransitChangeQuoteChangesItemField:
    if value in TRANSIT_CHANGE_QUOTE_CHANGES_ITEM_FIELD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRANSIT_CHANGE_QUOTE_CHANGES_ITEM_FIELD_VALUES!r}")
