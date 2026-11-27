from typing import Literal

BundleItemState = Literal['completed', 'draft', 'failed', 'inProgress']

BUNDLE_ITEM_STATE_VALUES: set[BundleItemState] = { 'completed', 'draft', 'failed', 'inProgress',  }

def check_bundle_item_state(value: str) -> BundleItemState:
    if value in BUNDLE_ITEM_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BUNDLE_ITEM_STATE_VALUES!r}")
