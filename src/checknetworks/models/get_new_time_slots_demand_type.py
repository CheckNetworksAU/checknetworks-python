from typing import Literal

GetNewTimeSlotsDemandType = Literal['Additional Install', 'Install - Deinstall', 'Non EU Jumper Only', 'Non Standard Install', 'Service Restoration', 'Standard Install']

GET_NEW_TIME_SLOTS_DEMAND_TYPE_VALUES: set[GetNewTimeSlotsDemandType] = { 'Additional Install', 'Install - Deinstall', 'Non EU Jumper Only', 'Non Standard Install', 'Service Restoration', 'Standard Install',  }

def check_get_new_time_slots_demand_type(value: str) -> GetNewTimeSlotsDemandType:
    if value in GET_NEW_TIME_SLOTS_DEMAND_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_NEW_TIME_SLOTS_DEMAND_TYPE_VALUES!r}")
