from typing import Literal

BundleStatus = Literal['cancelled', 'completed', 'draft', 'inProgress']

BUNDLE_STATUS_VALUES: set[BundleStatus] = { 'cancelled', 'completed', 'draft', 'inProgress',  }

def check_bundle_status(value: str) -> BundleStatus:
    if value in BUNDLE_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BUNDLE_STATUS_VALUES!r}")
