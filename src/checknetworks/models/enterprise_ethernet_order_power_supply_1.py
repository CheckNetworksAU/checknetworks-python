from typing import Literal

EnterpriseEthernetOrderPowerSupply1 = Literal['AC (240V)', 'DC (-48V)']

ENTERPRISE_ETHERNET_ORDER_POWER_SUPPLY_1_VALUES: set[EnterpriseEthernetOrderPowerSupply1] = { 'AC (240V)', 'DC (-48V)',  }

def check_enterprise_ethernet_order_power_supply_1(value: str) -> EnterpriseEthernetOrderPowerSupply1:
    if value in ENTERPRISE_ETHERNET_ORDER_POWER_SUPPLY_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ENTERPRISE_ETHERNET_ORDER_POWER_SUPPLY_1_VALUES!r}")
