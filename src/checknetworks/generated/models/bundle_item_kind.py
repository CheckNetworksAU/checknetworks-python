from typing import Literal

BundleItemKind = Literal['dataOrder', 'numberOrder', 'trunk']

BUNDLE_ITEM_KIND_VALUES: set[BundleItemKind] = { 'dataOrder', 'numberOrder', 'trunk',  }

def check_bundle_item_kind(value: str) -> BundleItemKind:
    if value in BUNDLE_ITEM_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BUNDLE_ITEM_KIND_VALUES!r}")
