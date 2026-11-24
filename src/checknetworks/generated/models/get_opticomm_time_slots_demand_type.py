from typing import Literal

GetOpticommTimeSlotsDemandType = Literal['Additional Install', 'Service Restoration', 'Single Truck Roll', 'Standard Install']

GET_OPTICOMM_TIME_SLOTS_DEMAND_TYPE_VALUES: set[GetOpticommTimeSlotsDemandType] = { 'Additional Install', 'Service Restoration', 'Single Truck Roll', 'Standard Install',  }

def check_get_opticomm_time_slots_demand_type(value: str) -> GetOpticommTimeSlotsDemandType:
    if value in GET_OPTICOMM_TIME_SLOTS_DEMAND_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_OPTICOMM_TIME_SLOTS_DEMAND_TYPE_VALUES!r}")
