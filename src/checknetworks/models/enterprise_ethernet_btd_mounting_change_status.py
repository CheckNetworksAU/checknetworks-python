from typing import Literal

EnterpriseEthernetBtdMountingChangeStatus = Literal['Done', 'Pending', 'Refused']

ENTERPRISE_ETHERNET_BTD_MOUNTING_CHANGE_STATUS_VALUES: set[EnterpriseEthernetBtdMountingChangeStatus] = { 'Done', 'Pending', 'Refused',  }

def check_enterprise_ethernet_btd_mounting_change_status(value: str) -> EnterpriseEthernetBtdMountingChangeStatus:
    if value in ENTERPRISE_ETHERNET_BTD_MOUNTING_CHANGE_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ENTERPRISE_ETHERNET_BTD_MOUNTING_CHANGE_STATUS_VALUES!r}")
