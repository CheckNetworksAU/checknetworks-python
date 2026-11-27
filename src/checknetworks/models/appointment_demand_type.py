from typing import Literal

AppointmentDemandType = Literal['Additional Install', 'Install - Deinstall', 'Non EU Jumper Only', 'Non Standard Install', 'Service Restoration', 'Standard Install']

APPOINTMENT_DEMAND_TYPE_VALUES: set[AppointmentDemandType] = { 'Additional Install', 'Install - Deinstall', 'Non EU Jumper Only', 'Non Standard Install', 'Service Restoration', 'Standard Install',  }

def check_appointment_demand_type(value: str) -> AppointmentDemandType:
    if value in APPOINTMENT_DEMAND_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {APPOINTMENT_DEMAND_TYPE_VALUES!r}")
