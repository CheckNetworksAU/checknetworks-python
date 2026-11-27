from typing import Literal

QuoteItemReferenceAction = Literal['ADD']

QUOTE_ITEM_REFERENCE_ACTION_VALUES: set[QuoteItemReferenceAction] = { 'ADD',  }

def check_quote_item_reference_action(value: str) -> QuoteItemReferenceAction:
    if value in QUOTE_ITEM_REFERENCE_ACTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {QUOTE_ITEM_REFERENCE_ACTION_VALUES!r}")
