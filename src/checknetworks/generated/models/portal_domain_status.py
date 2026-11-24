from typing import Literal

PortalDomainStatus = Literal['failed', 'pending', 'verified']

PORTAL_DOMAIN_STATUS_VALUES: set[PortalDomainStatus] = { 'failed', 'pending', 'verified',  }

def check_portal_domain_status(value: str) -> PortalDomainStatus:
    if value in PORTAL_DOMAIN_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PORTAL_DOMAIN_STATUS_VALUES!r}")
