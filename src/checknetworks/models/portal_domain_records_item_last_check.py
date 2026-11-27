from typing import Literal

PortalDomainRecordsItemLastCheck = Literal['failed', 'not_checked', 'passed']

PORTAL_DOMAIN_RECORDS_ITEM_LAST_CHECK_VALUES: set[PortalDomainRecordsItemLastCheck] = { 'failed', 'not_checked', 'passed',  }

def check_portal_domain_records_item_last_check(value: str) -> PortalDomainRecordsItemLastCheck:
    if value in PORTAL_DOMAIN_RECORDS_ITEM_LAST_CHECK_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PORTAL_DOMAIN_RECORDS_ITEM_LAST_CHECK_VALUES!r}")
