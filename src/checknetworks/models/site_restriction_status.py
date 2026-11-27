from typing import Literal

SiteRestrictionStatus = Literal['Product Unavailable', 'Valid']

SITE_RESTRICTION_STATUS_VALUES: set[SiteRestrictionStatus] = { 'Product Unavailable', 'Valid',  }

def check_site_restriction_status(value: str) -> SiteRestrictionStatus:
    if value in SITE_RESTRICTION_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SITE_RESTRICTION_STATUS_VALUES!r}")
