from typing import Literal

BrandStatus = Literal['awaiting_approval', 'closed', 'live', 'setting_up']

BRAND_STATUS_VALUES: set[BrandStatus] = { 'awaiting_approval', 'closed', 'live', 'setting_up',  }

def check_brand_status(value: str) -> BrandStatus:
    if value in BRAND_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BRAND_STATUS_VALUES!r}")
