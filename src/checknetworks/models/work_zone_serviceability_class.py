from typing import Literal

WorkZoneServiceabilityClass = Literal['1', '12', '13', '2', '21', '22', '23', '24', '3', '31', '32', '33', '34', '4', '5', '6', '7', '8', '9']

WORK_ZONE_SERVICEABILITY_CLASS_VALUES: set[WorkZoneServiceabilityClass] = { '1', '12', '13', '2', '21', '22', '23', '24', '3', '31', '32', '33', '34', '4', '5', '6', '7', '8', '9',  }

def check_work_zone_serviceability_class(value: str) -> WorkZoneServiceabilityClass:
    if value in WORK_ZONE_SERVICEABILITY_CLASS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WORK_ZONE_SERVICEABILITY_CLASS_VALUES!r}")
