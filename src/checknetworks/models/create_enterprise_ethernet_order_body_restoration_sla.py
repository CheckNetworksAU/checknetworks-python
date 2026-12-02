from typing import Literal

CreateEnterpriseEthernetOrderBodyRestorationSla = Literal['Premium - 12 (24/7)', 'Premium - 4 (24/7)', 'Premium - 8 (24/7)', 'Standard - 12 (Business Hours)']

CREATE_ENTERPRISE_ETHERNET_ORDER_BODY_RESTORATION_SLA_VALUES: set[CreateEnterpriseEthernetOrderBodyRestorationSla] = { 'Premium - 12 (24/7)', 'Premium - 4 (24/7)', 'Premium - 8 (24/7)', 'Standard - 12 (Business Hours)',  }

def check_create_enterprise_ethernet_order_body_restoration_sla(value: str) -> CreateEnterpriseEthernetOrderBodyRestorationSla:
    if value in CREATE_ENTERPRISE_ETHERNET_ORDER_BODY_RESTORATION_SLA_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_ENTERPRISE_ETHERNET_ORDER_BODY_RESTORATION_SLA_VALUES!r}")
