from typing import Literal

EnterpriseEthernetBtdMountingChangeMounting = Literal['Rack', 'Wall']

ENTERPRISE_ETHERNET_BTD_MOUNTING_CHANGE_MOUNTING_VALUES: set[EnterpriseEthernetBtdMountingChangeMounting] = { 'Rack', 'Wall',  }

def check_enterprise_ethernet_btd_mounting_change_mounting(value: str) -> EnterpriseEthernetBtdMountingChangeMounting:
    if value in ENTERPRISE_ETHERNET_BTD_MOUNTING_CHANGE_MOUNTING_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ENTERPRISE_ETHERNET_BTD_MOUNTING_CHANGE_MOUNTING_VALUES!r}")
