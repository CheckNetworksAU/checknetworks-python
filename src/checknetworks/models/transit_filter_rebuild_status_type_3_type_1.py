from typing import Literal

TransitFilterRebuildStatusType3Type1 = Literal['applied', 'failed', 'pending']

TRANSIT_FILTER_REBUILD_STATUS_TYPE_3_TYPE_1_VALUES: set[TransitFilterRebuildStatusType3Type1] = { 'applied', 'failed', 'pending',  }

def check_transit_filter_rebuild_status_type_3_type_1(value: str) -> TransitFilterRebuildStatusType3Type1:
    if value in TRANSIT_FILTER_REBUILD_STATUS_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRANSIT_FILTER_REBUILD_STATUS_TYPE_3_TYPE_1_VALUES!r}")
