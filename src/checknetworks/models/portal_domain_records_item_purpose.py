from typing import Literal

PortalDomainRecordsItemPurpose = Literal['ownership', 'routing']

PORTAL_DOMAIN_RECORDS_ITEM_PURPOSE_VALUES: set[PortalDomainRecordsItemPurpose] = { 'ownership', 'routing',  }

def check_portal_domain_records_item_purpose(value: str) -> PortalDomainRecordsItemPurpose:
    if value in PORTAL_DOMAIN_RECORDS_ITEM_PURPOSE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PORTAL_DOMAIN_RECORDS_ITEM_PURPOSE_VALUES!r}")
