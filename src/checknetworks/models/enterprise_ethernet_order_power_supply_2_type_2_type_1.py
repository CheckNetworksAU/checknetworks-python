from typing import Literal

EnterpriseEthernetOrderPowerSupply2Type2Type1 = Literal['AC (240V)', 'DC (-48V)']

ENTERPRISE_ETHERNET_ORDER_POWER_SUPPLY_2_TYPE_2_TYPE_1_VALUES: set[EnterpriseEthernetOrderPowerSupply2Type2Type1] = { 'AC (240V)', 'DC (-48V)',  }

def check_enterprise_ethernet_order_power_supply_2_type_2_type_1(value: str) -> EnterpriseEthernetOrderPowerSupply2Type2Type1:
    if value in ENTERPRISE_ETHERNET_ORDER_POWER_SUPPLY_2_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ENTERPRISE_ETHERNET_ORDER_POWER_SUPPLY_2_TYPE_2_TYPE_1_VALUES!r}")
