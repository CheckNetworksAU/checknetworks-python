from typing import Literal

FaxDomainCheckInboundStatus = Literal['error', 'fail', 'forwarding', 'ok', 'unset']

FAX_DOMAIN_CHECK_INBOUND_STATUS_VALUES: set[FaxDomainCheckInboundStatus] = { 'error', 'fail', 'forwarding', 'ok', 'unset',  }

def check_fax_domain_check_inbound_status(value: str) -> FaxDomainCheckInboundStatus:
    if value in FAX_DOMAIN_CHECK_INBOUND_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {FAX_DOMAIN_CHECK_INBOUND_STATUS_VALUES!r}")
