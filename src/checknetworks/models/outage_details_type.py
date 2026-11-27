from typing import Literal

OutageDetailsType = Literal['Emergency Interruption', 'Network Maintenance', 'Network Restoration', 'Planned Emergency Interruption', 'Planned Network Maintenance', 'Planned Network Upgrade', 'Unexpected Interruption']

OUTAGE_DETAILS_TYPE_VALUES: set[OutageDetailsType] = { 'Emergency Interruption', 'Network Maintenance', 'Network Restoration', 'Planned Emergency Interruption', 'Planned Network Maintenance', 'Planned Network Upgrade', 'Unexpected Interruption',  }

def check_outage_details_type(value: str) -> OutageDetailsType:
    if value in OUTAGE_DETAILS_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OUTAGE_DETAILS_TYPE_VALUES!r}")
