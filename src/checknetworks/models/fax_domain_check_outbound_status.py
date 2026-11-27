from typing import Literal

FaxDomainCheckOutboundStatus = Literal['unknown', 'unset']

FAX_DOMAIN_CHECK_OUTBOUND_STATUS_VALUES: set[FaxDomainCheckOutboundStatus] = { 'unknown', 'unset',  }

def check_fax_domain_check_outbound_status(value: str) -> FaxDomainCheckOutboundStatus:
    if value in FAX_DOMAIN_CHECK_OUTBOUND_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {FAX_DOMAIN_CHECK_OUTBOUND_STATUS_VALUES!r}")
