from typing import Literal

SiteRestrictionServiceabilityStatus = Literal['Rejected', 'Serviceable', 'Serviceable - Shortfall']

SITE_RESTRICTION_SERVICEABILITY_STATUS_VALUES: set[SiteRestrictionServiceabilityStatus] = { 'Rejected', 'Serviceable', 'Serviceable - Shortfall',  }

def check_site_restriction_serviceability_status(value: str) -> SiteRestrictionServiceabilityStatus:
    if value in SITE_RESTRICTION_SERVICEABILITY_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SITE_RESTRICTION_SERVICEABILITY_STATUS_VALUES!r}")
