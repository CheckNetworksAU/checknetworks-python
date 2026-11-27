from typing import Literal

TrunkIpEntryType = Literal['cidr', 'host']

TRUNK_IP_ENTRY_TYPE_VALUES: set[TrunkIpEntryType] = { 'cidr', 'host',  }

def check_trunk_ip_entry_type(value: str) -> TrunkIpEntryType:
    if value in TRUNK_IP_ENTRY_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRUNK_IP_ENTRY_TYPE_VALUES!r}")
