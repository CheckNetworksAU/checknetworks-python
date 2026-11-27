from typing import Literal

NetworkOutageSeverityType2Type1 = Literal['major', 'significant_local']

NETWORK_OUTAGE_SEVERITY_TYPE_2_TYPE_1_VALUES: set[NetworkOutageSeverityType2Type1] = { 'major', 'significant_local',  }

def check_network_outage_severity_type_2_type_1(value: str) -> NetworkOutageSeverityType2Type1:
    if value in NETWORK_OUTAGE_SEVERITY_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NETWORK_OUTAGE_SEVERITY_TYPE_2_TYPE_1_VALUES!r}")
