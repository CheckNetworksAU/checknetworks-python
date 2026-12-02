from typing import Literal

EnterpriseEthernetOrderRestorationSla = Literal['Premium - 12 (24/7)', 'Premium - 4 (24/7)', 'Premium - 8 (24/7)', 'Standard - 12 (Business Hours)']

ENTERPRISE_ETHERNET_ORDER_RESTORATION_SLA_VALUES: set[EnterpriseEthernetOrderRestorationSla] = { 'Premium - 12 (24/7)', 'Premium - 4 (24/7)', 'Premium - 8 (24/7)', 'Standard - 12 (Business Hours)',  }

def check_enterprise_ethernet_order_restoration_sla(value: str) -> EnterpriseEthernetOrderRestorationSla:
    if value in ENTERPRISE_ETHERNET_ORDER_RESTORATION_SLA_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ENTERPRISE_ETHERNET_ORDER_RESTORATION_SLA_VALUES!r}")
