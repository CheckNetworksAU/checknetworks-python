from typing import Literal

TransitFilterRebuildStatusType2Type1 = Literal['applied', 'failed', 'pending']

TRANSIT_FILTER_REBUILD_STATUS_TYPE_2_TYPE_1_VALUES: set[TransitFilterRebuildStatusType2Type1] = { 'applied', 'failed', 'pending',  }

def check_transit_filter_rebuild_status_type_2_type_1(value: str) -> TransitFilterRebuildStatusType2Type1:
    if value in TRANSIT_FILTER_REBUILD_STATUS_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRANSIT_FILTER_REBUILD_STATUS_TYPE_2_TYPE_1_VALUES!r}")
