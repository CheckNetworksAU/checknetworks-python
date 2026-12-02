from typing import Literal

CreateEnterpriseEthernetOrderBodyPowerSupply2Type3Type1 = Literal['AC (240V)', 'DC (-48V)']

CREATE_ENTERPRISE_ETHERNET_ORDER_BODY_POWER_SUPPLY_2_TYPE_3_TYPE_1_VALUES: set[CreateEnterpriseEthernetOrderBodyPowerSupply2Type3Type1] = { 'AC (240V)', 'DC (-48V)',  }

def check_create_enterprise_ethernet_order_body_power_supply_2_type_3_type_1(value: str) -> CreateEnterpriseEthernetOrderBodyPowerSupply2Type3Type1:
    if value in CREATE_ENTERPRISE_ETHERNET_ORDER_BODY_POWER_SUPPLY_2_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_ENTERPRISE_ETHERNET_ORDER_BODY_POWER_SUPPLY_2_TYPE_3_TYPE_1_VALUES!r}")
