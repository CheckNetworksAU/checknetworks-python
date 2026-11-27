from typing import Literal

WorkZoneRegion = Literal['Isolated', 'Limited Access', 'Major Rural', 'Minor Rural', 'Remote', 'Urban']

WORK_ZONE_REGION_VALUES: set[WorkZoneRegion] = { 'Isolated', 'Limited Access', 'Major Rural', 'Minor Rural', 'Remote', 'Urban',  }

def check_work_zone_region(value: str) -> WorkZoneRegion:
    if value in WORK_ZONE_REGION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WORK_ZONE_REGION_VALUES!r}")
