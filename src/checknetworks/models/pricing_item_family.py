from typing import Literal

PricingItemFamily = Literal['addon', 'calls', 'colocation', 'enterprise_ethernet', 'ethernet_access', 'fax', 'fee', 'hosted_pbx', 'nbn', 'number', 'number_porting', 'opticomm', 'other', 'residential_line', 'sip_trunk', 'sms', 'software', 'vpn']

PRICING_ITEM_FAMILY_VALUES: set[PricingItemFamily] = { 'addon', 'calls', 'colocation', 'enterprise_ethernet', 'ethernet_access', 'fax', 'fee', 'hosted_pbx', 'nbn', 'number', 'number_porting', 'opticomm', 'other', 'residential_line', 'sip_trunk', 'sms', 'software', 'vpn',  }

def check_pricing_item_family(value: str) -> PricingItemFamily:
    if value in PRICING_ITEM_FAMILY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRICING_ITEM_FAMILY_VALUES!r}")
