from typing import Literal

NetworkOutageYourAffectedServicesType0ItemCategory = Literal['colocation', 'data', 'fax', 'hosted_pbx', 'mobile', 'platform', 'sms', 'teams', 'transit', 'voice']

NETWORK_OUTAGE_YOUR_AFFECTED_SERVICES_TYPE_0_ITEM_CATEGORY_VALUES: set[NetworkOutageYourAffectedServicesType0ItemCategory] = { 'colocation', 'data', 'fax', 'hosted_pbx', 'mobile', 'platform', 'sms', 'teams', 'transit', 'voice',  }

def check_network_outage_your_affected_services_type_0_item_category(value: str) -> NetworkOutageYourAffectedServicesType0ItemCategory:
    if value in NETWORK_OUTAGE_YOUR_AFFECTED_SERVICES_TYPE_0_ITEM_CATEGORY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NETWORK_OUTAGE_YOUR_AFFECTED_SERVICES_TYPE_0_ITEM_CATEGORY_VALUES!r}")
