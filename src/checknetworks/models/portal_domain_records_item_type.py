from typing import Literal

PortalDomainRecordsItemType = Literal['CNAME', 'TXT']

PORTAL_DOMAIN_RECORDS_ITEM_TYPE_VALUES: set[PortalDomainRecordsItemType] = { 'CNAME', 'TXT',  }

def check_portal_domain_records_item_type(value: str) -> PortalDomainRecordsItemType:
    if value in PORTAL_DOMAIN_RECORDS_ITEM_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PORTAL_DOMAIN_RECORDS_ITEM_TYPE_VALUES!r}")
